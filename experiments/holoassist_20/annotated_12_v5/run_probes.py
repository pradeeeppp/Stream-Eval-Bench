"""Resumable, gold-free Qwen inference for the frozen diagnostic probes."""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from build import HERE, BASE, ROOT, SEED, sha, load, dump

ARCHIVE = BASE / 'belief_revision_v1'
sys.path.insert(0, str(ARCHIVE))
from run import Backend, CONFIG


def prompt(t):
    times = ', '.join(f"{f['actual_pts_seconds']:.6f}" for f in t['frames'])
    choices = t['allowed_answers']
    if choices:
        instruction = 'Return exactly one label: ' + ', '.join(choices)
    else:
        instruction = ('Return YES or NO for a Boolean property. For illumination or phase, '
                       'return only the short lowercase state value.')
    return f"Use only the supplied captures in order at {times} seconds.\n{t['question']}\n{instruction}. No explanation."


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--limit', type=int)
    parser.add_argument('--device', default='mps')
    args = parser.parse_args()
    src = HERE / 'annotation_layer_inputs.json'
    tasks = load(src)['tasks']
    out = HERE / 'runs' / 'qwen3b_probes'
    out.mkdir(parents=True, exist_ok=True)
    model = Path(load(ARCHIVE / 'model_manifest.json')['local_path'])
    pin = load(HERE / 'checkpoint_reference.json')
    if {p.name:sha(p) for p in model.iterdir() if p.is_file()} != pin['checkpoint_files_sha256']:
        raise ValueError('Checkpoint mismatch')
    for path, digest in {(f['path'],f['sha256']) for t in tasks for f in t['frames']}:
        if sha(ROOT / path) != digest:
            raise ValueError(path)
    CONFIG.update(seed=SEED, max_new_tokens=12, min_pixels_per_frame=448*252,
                  max_pixels_per_frame=448*252)
    signature = dict(inputs_sha256=sha(src), checkpoint=sha(HERE/'checkpoint_reference.json'),
                     runner=sha(Path(__file__)), backend=sha(ARCHIVE/'run.py'),
                     device=args.device, seed=SEED, model=pin['model_id'], revision=pin['revision'])
    manifest = out/'execution.json'
    if manifest.exists() and load(manifest) != signature:
        raise ValueError('Different run configuration')
    manifest.write_text(dump(signature))
    backend = None
    predictions = {}
    first = [next(i for i,t in enumerate(tasks) if t['layer']==l) for l in 'BACE']
    for i in dict.fromkeys(first + list(range(len(tasks)))):
        t = tasks[i]
        path = out/f'{i:04}.json'
        if not path.exists():
            if backend is None:
                backend = Backend(str(model), args.device)
            pixels = 448*252 if t['layer']=='A' else 644*364
            backend.processor.video_processor.size = dict(shortest_edge=pixels,longest_edge=pixels)
            frames = []
            for f in t['frames']:
                with Image.open(ROOT/f['path']) as im:
                    frames.append(np.asarray(im.convert('RGB')))
            raw, meta = backend.generate(prompt(t), [np.stack(frames)], [1.0])
            tmp = path.with_suffix('.tmp')
            tmp.write_text(dump(dict(task_id=t['task_id'], prompt=prompt(t), raw=raw, metadata=meta)))
            tmp.replace(path)
        record = load(path)
        assert record['task_id']==t['task_id'] and record['prompt']==prompt(t)
        predictions[t['task_id']] = record['raw']
        n = len(predictions)
        if n<=4 or n%10==0:
            print(n, t['layer'], repr(record['raw']), record['metadata']['generation_seconds'],flush=True)
        if n==args.limit:
            break
    (out/'predictions.json').write_text(dump(dict(inputs_sha256=sha(src),predictions=predictions)))


if __name__=='__main__':
    main()
