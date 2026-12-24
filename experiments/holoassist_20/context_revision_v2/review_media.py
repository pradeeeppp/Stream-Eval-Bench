"""Extract new, native-indexed reveal/continuity screening views. No model calls."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import math
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = HERE.parent
WINDOWS = {
    'HA01': [(45, 60, .5)], 'HA02': [(56, 69, .5)],
    'HA03': [(10, 38, 1)], 'HA04': [(14, 25, .5)],
    'HA05': [(22, 40, .75)], 'HA06': [(73, 83, .5)],
    'HA07': [(41, 61, .75)], 'HA08': [(124, 139, .5)],
    'HA09': [(8, 18, .5)], 'HA10': [(24, 57, 1)],
    'HB01': [(12, 23, .5)], 'HB02': [(14, 23, .5)],
    'HB03': [(31, 41, .5)], 'HB04': [(16, 28, .5)],
    'HB05': [(23, 34, .5)], 'HB06': [(74, 84, .5)],
    'HB07': [(4, 17, .5)], 'HB08': [(98, 104, .25)],
    'HB09': [(49, 58, .5), (76, 86, .5)], 'HB10': [(165, 189, .75)],
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def extract(sid):
    from PIL import Image, ImageDraw
    graph_path = BASE / f'online_pilot_v0/reviews/batch_v1/{sid}/evidence_graph.json'
    graph = json.loads(graph_path.read_text())
    source = BASE / graph['source']['video_path']
    assert sha(source) == graph['source']['sha256'], sid
    pts_path = BASE / f'full_review/batch_v1/{sid}/pts.json'
    pts = json.loads(pts_path.read_text())
    indices = sorted({min(range(len(pts)), key=lambda i: abs(pts[i] - t))
                      for start, end, gap in WINDOWS[sid]
                      for t in [start + n * gap for n in range(int((end-start)/gap)+1)]})
    directory = HERE / 'media' / sid
    directory.mkdir(parents=True, exist_ok=True)
    expr = '+'.join(f'eq(n\\,{i})' for i in indices)
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-i', str(source),
                    '-an', '-vf', 'select=' + expr, '-fps_mode', 'passthrough',
                    '-start_number', '0', '-q:v', '2', '-y', str(directory / '%03d.jpg')], check=True)
    frames = []
    sheet = Image.new('RGB', (5 * 384, math.ceil(len(indices)/5) * 240), '#17212B')
    draw = ImageDraw.Draw(sheet)
    for j, idx in enumerate(indices):
        p = directory / f'{j:03d}.jpg'
        img = Image.open(p).convert('RGB'); img.thumbnail((384, 216))
        x, y = j % 5 * 384, j // 5 * 240
        sheet.paste(img, (x, y))
        draw.text((x+5, y+218), f'{sid} n={idx} | {pts[idx]:.6f} s', fill='white')
        frames.append({'native_frame_index': idx, 'source_pts_seconds': pts[idx],
                       'path': p.relative_to(ROOT).as_posix(), 'sha256': sha(p)})
    view = directory / 'reveal_screen.png'; sheet.save(view)
    overview_material = next(m for m in graph['review']['material'] if m['name'] == 'overview')
    overview = BASE / overview_material['sheets'][0]['path']
    result = {'source_id': sid, 'source_sha256': graph['source']['sha256'],
              'source_video': source.relative_to(ROOT).as_posix(),
              'graph_sha256': sha(graph_path), 'pts_sha256': sha(pts_path),
              'overview': {'path': overview.relative_to(ROOT).as_posix(), 'sha256': sha(overview),
                           'frames': [{'native_frame_index': i, 'source_pts_seconds': pts[i]}
                                      for i in overview_material['native_indices']]},
              'screening_windows_requested_seconds': WINDOWS[sid],
              'frames': frames, 'screen': {'path': view.relative_to(ROOT).as_posix(), 'sha256': sha(view)},
              'extraction_status': 'extracted_not_automatically_visually_verified',
              'continuous_native_rate_review': False, 'audio_reviewed': False}
    print(f'{sid}: {len(frames)} native frames extracted', flush=True)
    return result


def main():
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(extract, WINDOWS))
    (HERE / 'review_manifest.json').write_text(json.dumps({
        'date': '2026-11-06', 'purpose': 'natural later-evidence and object-continuity screening',
        'sources': results}, indent=2) + '\n')


if __name__ == '__main__':
    main()
