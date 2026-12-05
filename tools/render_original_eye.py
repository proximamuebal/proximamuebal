"""Render the MIT upstream Python engine directly, never the recorded footage.
Build a six-second 60 FPS loop; the same spherical model draws every frame."""
from pathlib import Path
import sys, math
import numpy as np
from PIL import Image, ImageFont, ImageDraw
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from crimson_eye import CrimsonEyeEngine, COLS, ROWS, RAMP_INK
e=CrimsonEyeEngine()
cw,ch=6,10
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',10)
masks=[]
for glyph in RAMP_INK:
    tile=Image.new('L',(cw,ch))
    ImageDraw.Draw(tile).text((0,-1),str(glyph),font=font,fill=255)
    masks.append(np.asarray(tile,dtype=np.uint16))
masks=np.stack(masks)
lut={str(g):i for i,g in enumerate(RAMP_INK)}
frames=[]
count=360
# Hold the exact neutral gaze; render every 60 Hz exposure of the blink.
# This avoids downloading hundreds of almost identical frames in README.
indices=[0,*range(187,204),204]
# Round cumulative timestamps, not individual intervals.
durations=[round(j*1000/60)-round(i*1000/60) for i,j in zip(indices,indices[1:]+[count])]
for i in indices:
    t=i/60
    b=(t-3.1)/.28
    blink=0
    if 0<=b<1:
        blink=math.sin(b/.37*math.pi/2) if b<.37 else 1. if b<.50 else math.sin((1-b)/.50*math.pi/2)
    yaw=0.0
    pitch=0.0
    chars,rgb=e.render_frame(t,yaw,pitch,1.12,.72*(1-blink),0)
    idx=np.vectorize(lut.__getitem__,otypes=[np.uint8])(chars)
    alpha=masks[idx][...,None]
    col=(rgb.astype(np.uint16)&240)[:,:,None,None,:]
    px=((col*alpha+np.array([3,3,4],dtype=np.uint16)*(255-alpha)+127)//255).astype(np.uint8)
    px=px.transpose(0,2,1,3,4).reshape(ROWS*ch,COLS*cw,3)
    frames.append(Image.fromarray(px))
dest=root/'assets/crimson-original.webp'
frames[0].save(dest,save_all=True,append_images=frames[1:],duration=durations,loop=0,quality=90,method=3)
with Image.open(dest) as im:
    assert im.size==(1008,740)
    assert 12<=im.n_frames<=len(indices), im.n_frames
    timing=[]
    for i in range(im.n_frames):
        im.seek(i);im.load();timing.append(im.info.get('duration'))
    assert sum(timing)==6000,timing
    assert max(timing[1:-1])<=34, timing
    assert timing[0]>=3000 and timing[-1]>=2500, timing
    assert dest.stat().st_size<4_000_000, dest.stat().st_size
    encoded=im.n_frames
print(f'PASS: 6s fixed gaze, {encoded} encoded exposures, 60 Hz blink timeline, {dest.stat().st_size} bytes')
