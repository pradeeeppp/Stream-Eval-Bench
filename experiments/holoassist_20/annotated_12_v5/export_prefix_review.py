"""Export exact prefix inputs and empty review forms; exclude reveals and gold."""
import json
from pathlib import Path
import shutil
import zipfile
from build import HERE,ROOT,load,sha,dump


def export(destination):
    forms=load(HERE/'prefix_review_forms.json')['forms']
    destination=Path(destination)
    if destination.exists():raise ValueError('Choose a fresh destination to avoid stale reveal files.')
    destination.mkdir(parents=True)
    for form in forms:
        cid=form['case_id'];folder=destination/cid;folder.mkdir()
        public={k:v for k,v in form.items() if k!='prefix_frames'}
        public['frames']=[]
        for i,frame in enumerate(form['prefix_frames']):
            source=ROOT/frame['path']
            if sha(source)!=frame['sha256']:raise ValueError('Prefix image hash mismatch.')
            name=f'{i:04d}.png';shutil.copyfile(source,folder/name)
            public['frames'].append(dict(file=name,capture_seconds=frame['actual_pts_seconds'],sha256=frame['sha256']))
        (folder/'review.json').write_text(dump(public))
    (destination/'README.txt').write_text(
        'Inspect each chronological prefix before viewing any reveal or annotations.\n'
        'Answer YES, NO or UNKNOWN from these exact images. Cite capture times and explain the judgment.\n'
        'Fill reviewer identity and prior reveal-exposure fields honestly. Do not infer a label from case naming or task order.\n'
        'This export contains no reveal images or proposed answers. Save prefix judgment before reviewing continuity.\n')
    zip_path=destination.with_suffix('.zip')
    if zip_path.exists():raise ValueError('Review zip already exists.')
    with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED) as out:
        for path in sorted(destination.rglob('*')):
            if path.is_file():out.write(path,path.relative_to(destination))
    return zip_path


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True)
    print(export(p.parse_args().output))
