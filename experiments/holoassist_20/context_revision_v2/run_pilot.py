"""Run the draft context tasks with the cached Qwen checkpoint."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib
import importlib.metadata
import json
import math
import re
import subprocess
import sys
import traceback

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
ROOT = HERE.parents[2]
ARCHIVE = BASE / 'belief_revision_v1'
sys.path.insert(0, str(ARCHIVE))
from run import Backend, save, utc
from protocol import CONFIG

SEED = 20261104
MAX_NEW_TOKENS = 160
ROLE = 'natural_retrospective_candidate'


def load(path):
    return json.loads(path.read_text())


def digest(path):
    with path.open('rb') as file:
        return hashlib.file_digest(file, 'sha256').hexdigest()


def uniform(pts, start, end, count):
    eligible = [index for index, time in enumerate(pts) if start < time <= end]
    if not eligible:
        raise ValueError(f'No frames in ({start}, {end}]')
    if len(eligible) <= count:
        return set(eligible)
    return {eligible[round(i * (len(eligible)-1)/(count-1))] for i in range(count)}


def anchored(pts, cutoff, refs, count=8):
    return sorted(uniform(pts, -math.inf, cutoff, count) |
                  {i for i in refs if pts[i] <= cutoff})


def binary_question(claim):
    return f'Is the following statement true: {claim}?'


def prepare(run_dir):
    annotations = load(HERE / 'annotations.json')
    review = load(HERE / 'review_manifest.json')
    if digest(HERE / 'review_manifest.json') != annotations['review_manifest_sha256']:
        raise ValueError('Review manifest differs from the annotation provenance')
    tasks_by_sample = defaultdict(list)
    for task in annotations['tasks']:
        tasks_by_sample[task['sample_id']].append(task)

    def prepare_source(source):
        sid = source['source_id']
        path = ROOT / source['source_video']
        pts_path = BASE / 'full_review' / 'batch_v1' / sid / 'pts.json'
        if digest(path) != source['source_sha256'] or digest(pts_path) != source['pts_sha256']:
            raise ValueError(f'Source identity changed for {sid}')
        pts = load(pts_path)
        tasks = tasks_by_sample[sid]
        codes = {t['task_id'].split('-')[-1]: t for t in tasks}
        state = codes['S']
        a, b = state['earlier_observation_seconds'], state['later_observation_seconds']
        refs = {r['native_frame_index'] for r in state['evidence_references']}
        prefix = anchored(pts, a, refs)
        update = sorted(uniform(pts, a, b, 4) | {i for i in refs if a < pts[i] <= b})
        prior_questions = {'S': state['question'], 'U': codes['U']['question']}
        prior_expected = {k: codes[k]['proposed_prefix_answer'] for k in prior_questions}
        post_questions = {k: codes[k]['question'] for k in ('S', 'H', 'U') if k in codes}
        post_expected = {k: codes[k]['proposed_post_evidence_answer'] for k in post_questions}
        requests = [
            request(f'{sid}-controls-prefix', 'controls_prefix', [prefix], prior_questions, prior_expected),
            request(f'{sid}-controls-post', 'controls_post', [update], post_questions, post_expected,
                    previous=f'{sid}-controls-prefix',
                    prior_note='The prior S answer describes the previous endpoint. It also corresponds to H, if H is requested now.'),
        ]
        for task in tasks:
            tid = task['task_id']
            if task['role'] == ROLE:
                first = task['historical_target_seconds']
                last = task['later_observation_seconds']
                task_refs = {r['native_frame_index'] for r in task['evidence_references']}
                questions = {'target': task['question']}
                expected = {'target': task['proposed_prefix_answer']}
                for protected in task['protected_claims']:
                    if protected['available_in_proposed_prefix']:
                        if 'claim' in protected:
                            questions['protected'] = binary_question(protected['claim'])
                            expected['protected'] = protected['proposed_value']
                            time = float(re.search(r' at ([0-9.]+) s', protected['claim'])[1])
                            task_refs.add(min(range(len(pts)), key=lambda i: abs(pts[i] - time)))
                        else:
                            questions['unsettled'] = codes['U']['question']
                            expected['unsettled'] = 'unknown'
                before = anchored(pts, first, task_refs, count=10)
                after = sorted(uniform(pts, first, last, 8) | {i for i in task_refs if first < pts[i] <= last})
                post_expected_r = {**expected, 'target': task['proposed_post_evidence_answer']}
                requests += [
                    request(f'{tid}-prefix', 'reveal_prefix', [before], questions, expected),
                    request(f'{tid}-post', 'reveal_post', [after], questions, post_expected_r, previous=f'{tid}-prefix'),
                    request(f'{tid}-joint', 'reveal_joint', [before, after], questions, post_expected_r),
                ]
            elif task['task_id'].endswith('-L'):
                anchors = sorted({r['native_frame_index'] for r in task['evidence_references']})
                requests.append(request(tid, 'association', [anchors], {'answer': task['question']},
                                        {'answer': task['proposed_post_evidence_answer']}))
        indices = sorted({index for req in requests for packet in req['packets'] for index in packet})
        out = run_dir / 'media' / sid
        out.mkdir(parents=True, exist_ok=True)
        expr = '+'.join(f'eq(n\\,{i})' for i in indices)
        # PNG preserves the decoded pixels before model preprocessing.
        command = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-threads', '2', '-i', str(path),
                   '-map', '0:v:0', '-an', '-vf', 'select=' + expr, '-fps_mode', 'passthrough',
                   '-frames:v', str(len(indices)), '-start_number', '0', '-y', str(out / '%04d.png')]
        subprocess.run(command, check=True)
        extracted = sorted(out.glob('*.png'))
        if len(extracted) != len(indices):
            raise ValueError(f'Wrong frame count for {sid}')
        frames = {i: {'native_frame_index': i, 'capture_seconds': pts[i],
                      'file': f.relative_to(run_dir).as_posix(), 'sha256': digest(f)}
                  for i, f in zip(indices, extracted)}
        for req in requests:
            req['sample_id'] = sid
            req['packets'] = [[frames[i] for i in packet] for packet in req['packets']]
        print(f'{sid}: froze {len(indices)} frames for {len(requests)} requests', flush=True)
        return requests, {'sample_id': sid, 'source_sha256': source['source_sha256'],
                          'source_video': source['source_video'], 'pts_sha256': source['pts_sha256'],
                          'unique_frames': len(indices)}

    with ThreadPoolExecutor(max_workers=3) as pool:
        prepared = list(pool.map(prepare_source, review['sources']))
    requests = [req for reqs, _ in prepared for req in reqs]
    # Run the core candidates first so partial runs cover that research question first.
    requests.sort(key=lambda req: not req['phase'].startswith('reveal_'))
    manifest = {'prepared_utc': utc(), 'status': 'exploratory_draft_annotations',
                'annotations_sha256': digest(HERE / 'annotations.json'),
                'review_manifest_sha256': digest(HERE / 'review_manifest.json'),
                'runner_sha256': digest(Path(__file__)),
                'ffmpeg_version': subprocess.check_output(['ffmpeg', '-version'], text=True).splitlines()[0],
                'sources': [source for _, source in prepared], 'requests': requests}
    save(run_dir / 'inputs.json', manifest)
    return manifest


def request(request_id, phase, packets, questions, expected, previous=None, prior_note=None):
    return {'request_id': request_id, 'phase': phase, 'packets': packets, 'questions': questions,
            'draft_expected': expected, 'previous': previous, 'prior_note': prior_note}


def prompt_for(req, previous):
    lines = [
        'Answer from the visual evidence. Use "unknown" if the evidence does not settle the requested claim.',
        'Answer a time-specific question about the stated capture time. A later physical state does not change what happened earlier.',
        'For a current observation, use the most recent capture time available.',
    ]
    for i, packet in enumerate(req['packets'], 1):
        times = ', '.join(f"{frame['capture_seconds']:.6f}" for frame in packet)
        lines.append(f'Video {i} contains frames in this order at source capture seconds: {times}.')
    if previous is not None:
        lines += ['Your exact earlier response, provided as memory:', previous]
        if req['prior_note']:
            lines.append(req['prior_note'])
        lines.append('The new video can support revisions to your earlier answer. Keep separate claims tied to their own capture times.')
    lines += [f'{key}: {question}' for key, question in req['questions'].items()]
    keys = list(req['questions'])
    if req['phase'].startswith('reveal_'):
        keys.append('basis')
        lines.append('For basis, briefly name the observation and any continuity needed to support your historical answer.')
    lines.append('Return one JSON object with these exact string-valued keys: ' + ', '.join(keys) + '.')
    if not req['phase'].startswith('reveal_') and req['phase'] != 'association':
        lines.append('Use exactly yes, no, or unknown as each value.')
    return '\n'.join(lines)


def infer(run_dir, manifest, max_calls):
    import numpy as np
    from PIL import Image
    model = load(ARCHIVE / 'model_manifest.json')
    model_path = Path(model['local_path'])
    weights = sorted(model_path.glob('model-*.safetensors'))
    if len(weights) != 2 or model['status'] != 'download_complete':
        raise ValueError('Cached checkpoint incomplete')
    config = {**CONFIG, 'max_new_tokens': MAX_NEW_TOKENS,
              'visual_memory': 'incremental current packet and verbatim response; reveal joint control retains both visual packets',
              'input_mode': 'fixed native frames with exact capture times in prompt and mean sampled fps per packet'}
    execution = {'model': model, 'device': 'mps', 'config': config,
                 'input_manifest_sha256': digest(run_dir / 'inputs.json'),
                 'runner_sha256': digest(Path(__file__)),
                 'checkpoint_files_sha256': {f.name: digest(f) for f in sorted(model_path.iterdir()) if f.is_file()},
                 'packages': {n: importlib.metadata.version(n) for n in
                              ['torch', 'torchvision', 'transformers', 'Pillow', 'numpy', 'accelerate', 'safetensors']}}
    execution_path = run_dir / 'execution.json'
    if execution_path.exists():
        if load(execution_path)['execution'] != execution:
            raise ValueError('Execution settings changed on resume')
    else:
        save(execution_path, {'started_utc': utc(), 'execution': execution})
    CONFIG['max_new_tokens'] = MAX_NEW_TOKENS
    out = run_dir / 'responses'
    out.mkdir(exist_ok=True)
    backend = Backend(model['local_path'], 'mps')
    print('Model loaded', flush=True)
    count = 0
    for req in manifest['requests']:
        rid = req['request_id']
        path = out / f'{rid}.json'
        if path.exists():
            continue
        if max_calls is not None and count >= max_calls:
            break
        previous = load(out / f"{req['previous']}.json")['raw_response'] if req['previous'] else None
        prompt = prompt_for(req, previous)
        videos, fps = [], []
        for packet in req['packets']:
            images = []
            for frame in packet:
                image_path = run_dir / frame['file']
                if digest(image_path) != frame['sha256']:
                    raise ValueError(f'Changed model input: {image_path}')
                with Image.open(image_path) as image:
                    images.append(np.array(image.convert('RGB')))
            videos.append(np.stack(images))
            span = packet[-1]['capture_seconds'] - packet[0]['capture_seconds']
            fps.append((len(packet)-1)/span if span else 1.0)
        started = utc()
        try:
            raw, meta = backend.generate(prompt, videos, fps)
        except Exception:
            save(run_dir / 'last_error.json', {'request_id': rid, 'started_utc': started,
                                              'traceback': traceback.format_exc()})
            raise
        save(path, {'request_id': rid, 'phase': req['phase'], 'started_utc': started,
                    'completed_utc': utc(), 'prompt': prompt, 'previous_raw_response': previous,
                    'fps': fps, 'raw_response': raw, **meta})
        count += 1
        print(f'{rid} ({meta["generation_seconds"]:.1f}s) {raw}', flush=True)
    print(f'{count} requests completed in this invocation', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-dir', required=True, type=Path)
    parser.add_argument('--prepare-only', action='store_true')
    parser.add_argument('--max-calls', type=int)
    args = parser.parse_args()
    args.run_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = args.run_dir / 'inputs.json'
    manifest = load(manifest_path) if manifest_path.exists() else prepare(args.run_dir)
    if manifest['runner_sha256'] != digest(Path(__file__)):
        raise ValueError('Runner differs from frozen input plan')
    if not args.prepare_only:
        infer(args.run_dir, manifest, args.max_calls)


if __name__ == '__main__':
    main()
