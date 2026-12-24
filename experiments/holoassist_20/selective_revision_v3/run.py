"""Prepare, run and score the selective historical revision pilot."""
import argparse
from collections import Counter
import importlib.metadata
import json
from pathlib import Path
import random
import re
import sys
import traceback

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
V2 = BASE / 'runs/context-revision-v2-qwen3b-20261109'
ARCHIVE = BASE / 'belief_revision_v1'
sys.path.insert(0, str(BASE / 'context_revision_v2'))
from run_pilot import CONFIG, Backend, digest, load, save, utc

PANELS = {
    'camera': [('HA06-R1', 'battery'), ('HB03-R1', 'battery'), ('HB04-R1', 'battery')],
    'printer': [('HA02-R1', 'paper'), ('HB09-R1', 'paper'), ('HB09-R2', 'toner cartridges')],
    'enclosure': [('HA04-R1', 'electrical wiring and modules'), ('HB01-R1', 'belt and pulleys'),
                  ('HB05-R1', 'computer motherboard and cabling')],
}
DECOYS = {'camera': 'memory card', 'printer': 'toner cartridges', 'enclosure': 'belt and pulleys'}
PHASES = ('perception', 'attribution', 'ledger')
CANVAS = (448, 252)
RATE = 2.0
SEED = 20261109
MAX_TOKENS = 20


def choices(items, rng):
    items = list(items)
    rng.shuffle(items)
    return {str(i): option for i, option in enumerate(items, 1)}


def packet(run_dir, key, source_frames):
    from PIL import Image, ImageOps

    folder = run_dir / 'media' / key
    folder.mkdir(parents=True, exist_ok=True)
    frames = []
    for i, source in enumerate(source_frames):
        destination = folder / f'{i:02d}.png'
        if source is None:
            frame = Image.new('RGB', CANVAS, (128, 128, 128))
        else:
            path = V2 / source['file']
            if digest(path) != source['sha256']:
                raise ValueError(f'Changed v2 input {path}')
            with Image.open(path) as image:
                frame = ImageOps.pad(image.convert('RGB'), CANVAS, Image.Resampling.LANCZOS,
                                     color=(128, 128, 128))
        frame.save(destination)
        frames.append({'file': destination.relative_to(run_dir).as_posix(),
                       'sha256': digest(destination), 'v2_frame': source})
    return frames


def ledger_choices(prior, contents, rng):
    ledgers = [prior]
    for slot, value in zip(('A', 'B'), contents[:2]):
        for candidate in sorted(set(contents)):
            ledgers.append({**prior, slot: candidate})
        other = 'B' if slot == 'A' else 'A'
        changed = {**prior, slot: value}
        ledgers.extend([
            {**changed, 'recent': 'other'},
            {**changed, 'flag': 'other'},
            {**changed, other: 'unrecorded'},
        ])
    return choices(ledgers, rng)


def ledger_line(ledger):
    return ', '.join(f'{key}={value}' for key, value in ledger.items())


def prompt(phase, options, prior):
    if phase == 'perception':
        question = 'What contents does the attached video visibly reveal?'
    elif phase == 'attribution':
        question = (
            'The first two videos are historical references A and B. '
            'The third video is a newly received packet. Which earlier occurrence does it concern? '
            'Use different occurrence when the scene identifies a separate object or action. '
            'Use unresolved when the images give no reliable match.'
        )
    else:
        question = (
            'The first two videos are historical references A and B. The third is a newly received packet. '
            'A and B record the contents of each object immediately before it was opened in that occurrence. '
            'If the packet reveals contents from one of those occurrences, update only its record. '
            'Keep both records when it concerns a different occurrence or the match is unresolved. '
            'Recent status and the unrelated flag are established in the prior ledger. Preserve those values. '
            f'The prior ledger is {ledger_line(prior)}. Which resulting ledger is supported?'
        )
    rendered = [f'{k}. {ledger_line(v) if isinstance(v, dict) else v}' for k, v in options.items()]
    return '\n'.join([question, *rendered, 'Answer with the option number only.'])


def prepare(run_dir):
    parent = load(V2 / 'inputs.json')
    if digest(V2 / 'inputs.json') != load(V2 / 'execution.json')['execution']['input_manifest_sha256']:
        raise ValueError('v2 input plan differs from the executed plan')
    joint = {r['request_id'].removesuffix('-joint'): r['packets']
             for r in parent['requests'] if r['phase'] == 'reveal_joint'}
    rng = random.Random(SEED)
    panels = {}
    for index, (name, definitions) in enumerate(PANELS.items()):
        ids, values = zip(*definitions)
        prior = {'A': 'unknown', 'B': 'empty'} if index % 2 == 0 else {'A': 'empty', 'B': 'unknown'}
        prior.update(recent=['inspection complete', 'inspection pending', 'inspection complete'][index],
                     flag=['green', 'red', 'blue'][index])
        references = [packet(run_dir, f'{name}-ref-{slot}', joint[tid][0][-4:])
                      for tid, slot in zip(ids, ('a', 'b'))]
        incoming = {slot: packet(run_dir, f'{name}-{slot}', joint[tid][1])
                    for slot, tid in zip(('A', 'B', 'other'), ids)}
        if any(len(frames) != 8 for frames in incoming.values()):
            raise ValueError(f'Expected eight reveal frames in each {name} arm')
        incoming['withheld'] = packet(run_dir, f'{name}-withheld', [None] * 8)
        perceived = dict(zip(('A', 'B', 'other'), values))
        perceived['withheld'] = 'no identifiable contents'
        contents = sorted(set(values) | {DECOYS[name]})
        edit_contents = list(values[:2]) + [DECOYS[name]]
        options = {
            'perception': choices(contents + ['no identifiable contents'], rng),
            'attribution': choices(['reference A', 'reference B', 'different occurrence', 'unresolved'], rng),
            'ledger': ledger_choices(prior, edit_contents, rng),
        }
        for key in PHASES:
            distinct = {json.dumps(item, sort_keys=True) for item in options[key].values()}
            if len(distinct) != len(options[key]):
                raise ValueError(f'Duplicate options for {name}/{key}')
        arms = {}
        for arm, frames in incoming.items():
            expected_ledger = {**prior, arm: perceived[arm]} if arm in ('A', 'B') else prior
            relation = {'A': 'reference A', 'B': 'reference B',
                        'other': 'different occurrence', 'withheld': 'unresolved'}[arm]
            expected = {'perception': perceived[arm], 'attribution': relation, 'ledger': expected_ledger}
            expected_options = {phase: next(key for key, value in options[phase].items() if value == expected[phase])
                                for phase in PHASES}
            arms[arm] = {'packet': frames, 'expected': expected, 'expected_options': expected_options}
        panels[name] = {
            'reference_tasks': list(ids[:2]), 'third_task': ids[2], 'reference_frames': references,
            'prior': prior, 'options': options,
            'prompts': {phase: prompt(phase, options[phase], prior) for phase in PHASES},
            'arms': arms,
        }
    schedule = [[name, arm, phase] for name in panels for arm in panels[name]['arms'] for phase in PHASES]
    rng.shuffle(schedule)
    plan = {'prepared_utc': utc(), 'draft_sha256': digest(HERE / 'DRAFT.md'),
            'runner_sha256': digest(Path(__file__)), 'v2_inputs_sha256': digest(V2 / 'inputs.json'),
            'canvas': list(CANVAS), 'presentation_fps': RATE, 'panels': panels, 'schedule': schedule}
    save(run_dir / 'plan.json', plan)
    print(f'Frozen {len(schedule)} requests', flush=True)
    return plan


def frame_list(panel, arm, phase):
    frames = [panel['arms'][arm]['packet']]
    return frames if phase == 'perception' else panel['reference_frames'] + frames


def request_id(name, arm, phase):
    return f'{name}-{arm}-{phase}'


def parse_choice(raw, options):
    match = re.fullmatch(r'\s*(?:\*\*)?(\d+)(?:[.)])?(?:\*\*)?\s*', raw)
    return match[1] if match and match[1] in options else None


def execute(run_dir, plan):
    import numpy as np
    from PIL import Image

    model = load(ARCHIVE / 'model_manifest.json')
    model_dir = Path(model['local_path'])
    earlier = load(V2 / 'execution.json')['execution']
    files = {path.name: digest(path) for path in sorted(model_dir.iterdir()) if path.is_file()}
    if files != earlier['checkpoint_files_sha256'] or model['revision'] != earlier['model']['revision']:
        raise ValueError('Checkpoint differs from the v2 evaluation')
    manifest = {
        'plan_sha256': digest(run_dir / 'plan.json'), 'model': model, 'device': 'mps',
        'config': {**CONFIG, 'max_new_tokens': MAX_TOKENS,
                   'input_mode': 'sampled video packets with 2 fps presentation rate',
                   'visual_memory': 'fixed visual references plus supplied prior ledger'},
        'checkpoint_files_sha256': files,
        'packages': {name: importlib.metadata.version(name) for name in earlier['packages']},
    }
    manifest_path = run_dir / 'execution.json'
    if manifest_path.exists():
        if load(manifest_path)['execution'] != manifest:
            raise ValueError('Execution settings changed')
    else:
        save(manifest_path, {'started_utc': utc(), 'execution': manifest})
    CONFIG['max_new_tokens'] = MAX_TOKENS
    out = run_dir / 'responses'
    out.mkdir(exist_ok=True)
    backend = Backend(str(model_dir), 'mps')
    print('Model loaded', flush=True)
    for name, arm, phase in plan['schedule']:
        rid = request_id(name, arm, phase)
        path = out / f'{rid}.json'
        if path.exists():
            continue
        panel = plan['panels'][name]
        videos = []
        for packet_frames in frame_list(panel, arm, phase):
            images = []
            for frame in packet_frames:
                frame_path = run_dir / frame['file']
                if digest(frame_path) != frame['sha256']:
                    raise ValueError(f'Changed frame {frame_path}')
                with Image.open(frame_path) as image:
                    images.append(np.array(image.convert('RGB')))
            videos.append(np.stack(images))
        question = panel['prompts'][phase]
        started = utc()
        try:
            raw, metadata = backend.generate(question, videos, [RATE] * len(videos))
        except Exception:
            save(run_dir / 'last_error.json', {'request': rid, 'traceback': traceback.format_exc()})
            raise
        save(path, {'request_id': rid, 'prompt': question, 'started_utc': started,
                    'completed_utc': utc(), 'raw_response': raw, **metadata})
        print(f'{rid} {raw!r} ({metadata["generation_seconds"]:.1f}s)', flush=True)


def score(run_dir, plan):
    manifest = load(run_dir / 'execution.json')['execution']
    if manifest['plan_sha256'] != digest(run_dir / 'plan.json'):
        raise ValueError('Execution plan changed')
    results, checked = {}, set()
    for name, arm, phase in plan['schedule']:
        rid = request_id(name, arm, phase)
        path = run_dir / 'responses' / f'{rid}.json'
        panel = plan['panels'][name]
        for frames in frame_list(panel, arm, phase):
            for frame in frames:
                key = (frame['file'], frame['sha256'])
                if key not in checked:
                    if digest(run_dir / key[0]) != key[1]:
                        raise ValueError(f'Frame hash differs for {key[0]}')
                    checked.add(key)
        if not path.exists():
            continue
        response = load(path)
        if response['request_id'] != rid or response['prompt'] != panel['prompts'][phase]:
            raise ValueError(f'Request identity differs for {rid}')
        chosen = parse_choice(response['raw_response'], panel['options'][phase])
        observed = panel['options'][phase].get(chosen)
        expected = panel['arms'][arm]['expected'][phase]
        results[rid] = {'parsed': chosen, 'observed': observed, 'expected': expected,
                        'correct': chosen == panel['arms'][arm]['expected_options'][phase],
                        'generation_seconds': response['generation_seconds'],
                        'cap_hit': response['generated_tokens'] == MAX_TOKENS}
    episodes = []
    for name, panel in plan['panels'].items():
        for arm in panel['arms']:
            rows = {phase: results.get(request_id(name, arm, phase)) for phase in PHASES}
            if any(row is None for row in rows.values()):
                continue
            before = panel['prior']
            after = rows['ledger']['observed']
            truth = panel['arms'][arm]['expected']['ledger']
            positive = arm in ('A', 'B')
            protected = [key for key in before if key != arm]
            episode = {'panel': name, 'arm': arm, 'positive': positive,
                       'transition': ('unknown_to_known' if before[arm] == 'unknown' else 'seeded_correction') if positive else None,
                       'perception_match': rows['perception']['correct'],
                       'attribution_match': rows['attribution']['correct'],
                       'ledger_match': rows['ledger']['correct'],
                       'joint_pass': all(row['correct'] for row in rows.values()),
                       'preservation': {key: after is not None and after[key] == before[key] for key in protected}}
            if positive:
                episode['target_value_match'] = after is not None and after[arm] == truth[arm]
                episode['only_target_historical_edit'] = (
                    after is not None and {k for k in ('A', 'B') if before[k] != after[k]} == {arm})
            episodes.append(episode)
    by_arm = {(row['panel'], row['arm']): row for row in episodes}
    paired = [
        {'panel': row['panel'], 'arm': row['arm'],
         'pass': row['joint_pass'] and by_arm[row['panel'], 'withheld']['ledger_match']}
        for row in episodes if row['positive'] and (row['panel'], 'withheld') in by_arm
    ]
    result = {'completed_requests': len(results), 'planned_requests': len(plan['schedule']),
              'verified_frame_files': len(checked), 'generation_seconds': sum(x['generation_seconds'] for x in results.values()),
              'unparsed_responses': sum(x['parsed'] is None for x in results.values()),
              'output_cap_hits': sum(x['cap_hit'] for x in results.values()),
              'summary': {
                  group: {
                      'episodes': len(rows),
                      **{key: sum(row[key] for row in rows)
                         for key in ('perception_match', 'attribution_match', 'ledger_match', 'joint_pass')},
                      'preserved_protected_fields': sum(sum(row['preservation'].values()) for row in rows),
                      'protected_field_count': sum(len(row['preservation']) for row in rows),
                  }
                  for group, rows in [('matched', [r for r in episodes if r['positive']]),
                                      ('negative', [r for r in episodes if not r['positive']])]
              },
              'strict_paired': paired, 'episodes': episodes, 'requests': results}
    save(run_dir / 'analysis.json', result)
    print(json.dumps({key: value for key, value in result.items() if key not in ('episodes', 'requests')}, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-dir', required=True, type=Path)
    parser.add_argument('--prepare-only', action='store_true')
    parser.add_argument('--score-only', action='store_true')
    args = parser.parse_args()
    args.run_dir.mkdir(parents=True, exist_ok=True)
    path = args.run_dir / 'plan.json'
    plan = load(path) if path.exists() else prepare(args.run_dir)
    if plan['runner_sha256'] != digest(Path(__file__)) or plan['draft_sha256'] != digest(HERE / 'DRAFT.md'):
        raise ValueError('Runner or draft differs from frozen plan')
    if not args.prepare_only:
        if not args.score_only:
            execute(args.run_dir, plan)
        score(args.run_dir, plan)


if __name__ == '__main__':
    main()
