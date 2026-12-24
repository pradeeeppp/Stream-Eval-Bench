"""Create evaluator-only contact sheets and every-native-frame continuity strips.

Evaluation images remain the existing 640 px 1 Hz snapshots. Dense 320 px
inspection frames are private annotation aids and never added to model inputs.
"""
from concurrent.futures import ThreadPoolExecutor
import bisect
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from PIL import Image, ImageDraw
from case_notes import CASES

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
BASE=HERE.parent
sys.path.insert(0,str(BASE/'guide_review_v4'))
from prepare_media import selection_expression


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare(item):
    cid,c=item
    source=next(s for s in json.loads((BASE/'guide_review_v4/media_manifest.json').read_text())['sources'] if s['sample_id']==c['sid'])
    start,pre,post,follow=c['times']
    folder=HERE/'media'/cid
    folder.mkdir(parents=True,exist_ok=True)
    snapshots=source['frames'][start:follow+1]
    sheets=[]
    for off in range(0,len(snapshots),48):
        batch=snapshots[off:off+48]
        im=Image.new('RGB',(1920,((len(batch)+5)//6)*202),'#17212B');d=ImageDraw.Draw(im)
        for j,f in enumerate(batch):
            with Image.open(ROOT/f['path']) as frame:
                thumbnail=frame.copy();thumbnail.thumbnail((320,180))
            x,y=j%6*320,j//6*202;im.paste(thumbnail,(x,y));d.text((x+3,y+183),f"{cid} {f['requested_seconds']} s | {f['actual_pts_seconds']:.3f}",fill='white')
        path=folder/f'episode_{off//48+1:02d}.jpg';im.save(path,quality=92)
        sheets.append(dict(path=path.relative_to(ROOT).as_posix(),sha256=sha(path),kind='episode_1hz',frames=[f['native_frame_index'] for f in batch]))
    pts=json.loads((BASE/f"full_review/batch_v1/{c['sid']}/pts.json").read_text())
    indices=list(range(bisect.bisect_left(pts,source['frames'][pre]['actual_pts_seconds']),bisect.bisect_right(pts,source['frames'][post]['actual_pts_seconds'])))
    out=folder/'native';out.mkdir(exist_ok=True)
    subprocess.run(['ffmpeg','-nostdin','-v','error','-threads','1','-i',str(ROOT/source['source_video']),'-an','-vf',f'select={selection_expression(indices)},scale=320:-2','-threads','1','-fps_mode','passthrough','-q:v','2','-y',str(out/'%05d.jpg')],check=True)
    frames=[]
    for j,index in enumerate(indices,1):
        path=out/f'{j:05d}.jpg';frames.append(dict(path=path.relative_to(ROOT).as_posix(),native_frame_index=index,actual_pts_seconds=pts[index],sha256=sha(path)))
    for off in range(0,len(frames),100):
        batch=frames[off:off+100];im=Image.new('RGB',(1920,((len(batch)+9)//10)*126),'#17212B');d=ImageDraw.Draw(im)
        for j,f in enumerate(batch):
            with Image.open(ROOT/f['path']) as frame:
                thumb=frame.copy();thumb.thumbnail((192,108))
            x,y=j%10*192,j//10*126;im.paste(thumb,(x,y));d.text((x+2,y+109),f"{f['native_frame_index']} {f['actual_pts_seconds']:.3f}s",fill='white')
        path=folder/f'continuity_{off//100+1:02d}.jpg';im.save(path,quality=92)
        sheets.append(dict(path=path.relative_to(ROOT).as_posix(),sha256=sha(path),kind='every_native_frame',frames=[f['native_frame_index'] for f in batch]))
    print(cid,len(snapshots),'snapshots',len(frames),'native continuity frames',flush=True)
    return dict(case_id=cid,sample_id=c['sid'],source_sha256=source['source_sha256'],native_frames=frames,contact_sheets=sheets)


def main():
    with ThreadPoolExecutor(max_workers=3) as pool:
        records=list(pool.map(prepare,CASES.items()))
    (HERE/'review_media_manifest.json').write_text(json.dumps(dict(schema_version='annotation_review_media_v1',cases=records),indent=2)+'\n')
    prepare_model_frames()


def prepare_model_frames():
    """Freeze the exact preprocessor-compatible rendition, without text overlays."""
    sources={s['sample_id']:s for s in json.loads((BASE/'guide_review_v4/media_manifest.json').read_text())['sources']}
    frames={}
    for c in CASES.values():
        sid=c['sid'];start,_,_,end=c['times']
        for source in sources[sid]['frames'][start:end+1]:
            key=f"{sid}:{source['requested_seconds']}"
            if key in frames:continue
            path=HERE/f"media/evaluation/{sid}/{source['requested_seconds']:06d}.png"
            path.parent.mkdir(parents=True,exist_ok=True)
            with Image.open(ROOT/source['path']) as im:
                im.convert('RGB').resize((448,252),Image.Resampling.LANCZOS).save(path)
            frames[key]=dict(**{k:v for k,v in source.items() if k not in ['path','sha256','resolution']},
                path=path.relative_to(ROOT).as_posix(),sha256=sha(path),resolution=[448,252],source_frame=source)
    (HERE/'evaluation_media_manifest.json').write_text(json.dumps(dict(
        rendition='RGB PNG, Pillow LANCZOS 448x252, no overlays, no audio',frames=frames),indent=2)+'\n')


if __name__=='__main__':main()
