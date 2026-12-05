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
durations=[round((i+1)*1000/60)-round(i*1000/60) for i in range(count)]
for i in range(count):
    t=i/60
    b=(t-3.1)/.28
    blink=0
    if 0<=b<1:
        blink=math.sin(b/.37*math.pi/2) if b<.37 else 1. if b<.50 else math.sin((1-b)/.50*math.pi/2)
    yaw=.009*math.sin(2*math.pi*t/6)+.003*math.sin(2*math.pi*7*t/6)
    pitch=.006*math.cos(2*math.pi*t/6)+.002*math.cos(2*math.pi*5*t/6)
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
    assert 350<=im.n_frames<=count, im.n_frames  # WebP may coalesce identical adjacent exposures
    timing=[]
    for i in range(im.n_frames):
        im.seek(i);im.load();timing.append(im.info.get('duration'))
    assert sum(timing)==6000,timing
    assert max(timing)<=34, max(timing)
    encoded=im.n_frames
print(f'PASS: {count} rendered frames, {encoded} encoded exposures, 60 FPS timeline, {dest.stat().st_size} bytes')
