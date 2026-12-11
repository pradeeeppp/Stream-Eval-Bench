"""Verify the cached image processor without loading model weights or inferring."""
import importlib.metadata
import json
from pathlib import Path
import numpy as np
from PIL import Image
from transformers import AutoProcessor

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
model=json.loads((HERE.parent/'belief_revision_v1/model_manifest.json').read_text())
processor=AutoProcessor.from_pretrained(model['local_path'],local_files_only=True,use_fast=False)
processor.video_processor.size={'shortest_edge':448*252,'longest_edge':448*252}
frame=next(iter(json.loads((HERE/'evaluation_media_manifest.json').read_text())['frames'].values()))
with Image.open(ROOT/frame['path']) as im:image=np.asarray(im.convert('RGB'))
batch=processor.video_processor(videos=[np.stack([image,image])],fps=[1.0],do_sample_frames=False,return_tensors='pt')
grid=batch['video_grid_thw'].tolist()
assert grid==[[1,18,32]],grid
record=dict(status='passed',model_id=model['model_id'],revision=model['revision'],
    model_weights_loaded=False,model_inference_performed=False,input_resolution=[448,252],
    processor_video_grid_thw=grid,spatial_resize_required=False,
    temporal_padding='two identical copies of same capture for tubelet size2',size=processor.video_processor.size,
    packages={name:importlib.metadata.version(name) for name in ['transformers','torch','Pillow','numpy']})
(HERE/'processor_audit.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record))
