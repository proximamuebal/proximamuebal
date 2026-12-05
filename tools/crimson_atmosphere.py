"""Add restrained film glints and edge motion to the EXISTING recorded eye loop.

The original asset is read-only. Preserve frame count, dimensions and playback timing.
"""
from pathlib import Path
import math
from PIL import Image, ImageChops, ImageEnhance

ROOT = Path(__file__).resolve().parents[1]
src = ROOT / 'assets/crimson-eye-60fps.webp'
dst = ROOT / 'assets/crimson-eye-atmosphere.webp'

def envelope(t, total):
    u = t / max(total, 1)
    # Two soft, short highlights per loop, at most 5.5% extra luminance.
    return sum(a * math.exp(-((u-c)/w)**2) for c,w,a in ((.27,.010,.042),(.76,.013,.055)))

def glitch_amount(t, total):
    # A single restrained 150 ms displacement, away from the seam.
    center = total * .66
    return max(0., 1. - abs(t-center)/75.) if total > 1000 else 0.

assert glitch_amount(0, 9000) == 0
assert glitch_amount(5940, 9000) == 1
assert glitch_amount(6100, 9000) == 0

def mesh_for(w,h,t,total):
    phase = 2*math.pi*t/max(total,1)
    def point(x,y):
        nx=(x-w/2)/(w/2); ny=(y-h/2)/(h/2)
        outer=min(1., max(0., (math.hypot(nx,ny)-.25)/.75))
        # Moving eyelid / skin boundaries, with the iris and pupil kept intact.
        dx=outer*w*.0038*math.sin(phase*2+ny*4.3)
        dy=outer*h*.0060*math.sin(phase*2+nx*4.7)
        return (min(w,max(0,x+dx)),min(h,max(0,y+dy)))
    xs=[round(i*w/12) for i in range(13)]
    ys=[round(i*h/10) for i in range(11)]
    return [((x0,y0,x1,y1),sum((point(x,y) for x,y in ((x0,y0),(x0,y1),(x1,y1),(x1,y0))),()))
            for x0,x1 in zip(xs,xs[1:]) for y0,y1 in zip(ys,ys[1:])]

with Image.open(src) as source:
    count=source.n_frames; size=source.size
    durations=[]
    for i in range(count):
        source.seek(i); durations.append(max(1, int(source.info.get('duration',17))))
    total=sum(durations); w,h=size
    frames=[]; t=0
    for i,duration in enumerate(durations):
        source.seek(i)
        frame=source.convert('RGB')
        warped=frame.transform(size, Image.Transform.MESH, mesh_for(w,h,t,total), resample=Image.Resampling.NEAREST)
        # Keep the ASCII glyphs sharp and the crimson-black contrast intact.
        pulse=envelope(t,total)
        breathing=.008*math.sin(2*math.pi*t/total)
        if abs(pulse+breathing)>.0005:
            warped=ImageEnhance.Brightness(warped).enhance(1+pulse+breathing)
        # Short horizontal displacement without color splitting or brightness flashes.
        g = glitch_amount(t, total)
        if g > 0:
            for k, fraction in enumerate((.19, .43, .76)):
                y = round(h * fraction)
                end = min(h, y + max(2, round(h * .013)))
                dx = round(w * .009 * g) * (-1 if k % 2 else 1)
                if dx:
                    band = warped.crop((0,y,w,end))
                    warped.paste(ImageChops.offset(band, dx, 0), (0,y))
        frames.append(warped)
        t+=duration
    frames[0].save(dst,save_all=True,append_images=frames[1:],duration=durations,loop=0,quality=88,method=3)
    del frames
with Image.open(dst) as result:
    assert result.n_frames == count, (result.n_frames,count)
    assert result.size == size
    timing=[]
    for i in range(result.n_frames):
        result.seek(i); timing.append(int(result.info.get('duration',17)))
    assert timing == durations, (sum(timing),total)
print(f'PASS: original {count} frames, {size[0]}x{size[1]}, {total}ms retained; {dst.stat().st_size} bytes')
