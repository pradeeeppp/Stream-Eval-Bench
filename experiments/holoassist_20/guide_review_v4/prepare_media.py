"""Extract one frame per source second and retain exact native frame provenance."""

from concurrent.futures import ThreadPoolExecutor
import bisect
import hashlib
import json
import math
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = HERE.parent


def selection_expression(indices):
    groups = [f'eq(n\\,{index})' for index in indices]
    while len(groups) > 1:
        groups = ['(' + '+'.join(groups[i:i + 8]) + ')'
                  for i in range(0, len(groups), 8)]
    return groups[0]


def digest(path):
    result = hashlib.sha256()
    with path.open('rb') as source:
        for block in iter(lambda: source.read(1024 * 1024), b''):
            result.update(block)
    return result.hexdigest()


def prepare(source):
    from PIL import Image, ImageDraw

    sid = source['source_id']
    path = ROOT / source['source_video']
    if digest(path) != source['source_sha256']:
        raise ValueError(f'{sid} source bytes changed')
    pts_path = BASE / 'full_review' / 'batch_v1' / sid / 'pts.json'
    pts = json.loads(pts_path.read_text())
    # Choose at or before each requested second so the sample cannot see ahead.
    requested = range(math.floor(pts[-1]) + 1)
    indices = [max(0, bisect.bisect_right(pts, second) - 1) for second in requested]
    folder = HERE / 'media' / sid
    folder.mkdir(parents=True, exist_ok=True)
    # Group sums to stay below FFmpeg's expression nesting limit on long clips.
    expression = selection_expression(indices)
    subprocess.run([
        'ffmpeg', '-nostdin', '-v', 'error', '-threads', '1', '-i', str(path),
        '-an', '-vf', f'select={expression},scale=640:-2', '-threads', '1',
        '-fps_mode', 'passthrough', '-start_number', '0', '-q:v', '2', '-y',
        str(folder / '%06d.jpg'),
    ], check=True)
    frames = []
    sheets = []
    for page in range(math.ceil(len(indices) / 48)):
        batch = list(enumerate(indices))[page * 48:(page + 1) * 48]
        sheet = Image.new('RGB', (1920, math.ceil(len(batch) / 6) * 202), '#17212B')
        draw = ImageDraw.Draw(sheet)
        for cell, (second, index) in enumerate(batch):
            frame = folder / f'{second:06d}.jpg'
            with Image.open(frame) as source_image:
                thumbnail = source_image.convert('RGB')
                resolution = list(source_image.size)
                thumbnail.thumbnail((320, 180))
            x, y = cell % 6 * 320, cell // 6 * 202
            sheet.paste(thumbnail, (x, y))
            draw.text((x + 4, y + 183), f'{sid} {second}s | PTS {pts[index]:.3f}', fill='white')
            frames.append({
                'requested_seconds': second, 'native_frame_index': index,
                'actual_pts_seconds': pts[index], 'path': frame.relative_to(ROOT).as_posix(),
                'sha256': digest(frame), 'resolution': resolution,
            })
        output = folder / f'sheet_{page + 1:02d}.jpg'
        sheet.save(output, quality=90)
        sheets.append({'path': output.relative_to(ROOT).as_posix(), 'sha256': digest(output),
                       'start_second': batch[0][0], 'end_second': batch[-1][0]})
    result = {
        'sample_id': sid, 'source_video': source['source_video'],
        'source_sha256': source['source_sha256'], 'last_frame_pts_seconds': pts[-1],
        'pts_sha256': digest(pts_path), 'sampling': 'latest frame at or before each integer source second',
        'audio_included': False, 'frames': frames, 'sheets': sheets,
    }
    (folder / 'manifest.json').write_text(json.dumps(result, indent=2) + '\n')
    print(f'{sid} {len(frames)} frames, {len(sheets)} sheets', flush=True)
    return result


def prepare_details(sources):
    """Reproduce the two newly inspected dense transition windows."""
    from PIL import Image, ImageDraw

    by_id = {s['sample_id']: s for s in sources}
    results = []
    for sid, start, end in [('HA03', 77.5, 80.0), ('HB06', 13.0, 16.5)]:
        pts = json.loads((BASE / f'full_review/batch_v1/{sid}/pts.json').read_text())
        indices = list(range(bisect.bisect_left(pts, start), bisect.bisect_right(pts, end), 3))
        folder = HERE / 'media' / sid / 'detail'
        folder.mkdir(exist_ok=True)
        subprocess.run([
            'ffmpeg', '-nostdin', '-v', 'error', '-i', str(ROOT / by_id[sid]['source_video']),
            '-an', '-vf', f'select={selection_expression(indices)},scale=640:-2',
            '-fps_mode', 'passthrough', '-q:v', '2', '-y', str(folder / '%04d.jpg'),
        ], check=True)
        frames = []
        sheet = Image.new('RGB', (1920, math.ceil(len(indices) / 6) * 202), '#17212B')
        draw = ImageDraw.Draw(sheet)
        for j, index in enumerate(indices, 1):
            path = folder / f'{j:04d}.jpg'
            with Image.open(path) as source_image:
                im = source_image.copy()
                im.thumbnail((320, 180))
                resolution = list(source_image.size)
            x, y = (j - 1) % 6 * 320, (j - 1) // 6 * 202
            sheet.paste(im, (x, y))
            draw.text((x + 4, y + 183), f'{sid} {pts[index]:.6f} s', fill='white')
            frames.append(dict(native_frame_index=index, actual_pts_seconds=pts[index],
                               path=path.relative_to(ROOT).as_posix(), sha256=digest(path),
                               resolution=resolution))
        sheet.save(folder / 'sheet.jpg', quality=90)
        results.append(dict(sample_id=sid, frames=frames, window_seconds=[start, end]))
    (HERE / 'detail_manifest.json').write_text(json.dumps({'sources': results}, indent=2) + '\n')


def main():
    sources = json.loads((BASE / 'context_revision_v2/review_manifest.json').read_text())['sources']
    with ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(prepare, sources))
    (HERE / 'media_manifest.json').write_text(json.dumps({
        'schema_version': 'guide_review_frames_v1', 'sources': results,
    }, indent=2) + '\n')
    prepare_details(results)


if __name__ == '__main__':
    main()
