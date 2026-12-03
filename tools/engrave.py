from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from pathlib import Path
import re, sys

def outlines(file, text, size, center, baseline, fill):
    f=TTFont(file); g=f.getGlyphSet(); cmap=f.getBestCmap(); scale=size/f['head'].unitsPerEm
    chars=[g[cmap[ord(c)]] for c in text]
    x=center-sum(a.width for a in chars)*scale/2
    parts=[]
    for c,a in zip(text,chars):
        pen=SVGPathPen(g); a.draw(pen)
        parts.append(f'<path d="{pen.getCommands()}" transform="translate({x:.3f} {baseline}) scale({scale:.6f} {-scale:.6f})" fill="{fill}"/>')
        x+=a.width*scale
    return '<g id="wordmark" aria-label="'+text+'">'+''.join(parts)+'</g>'

p=Path('assets/archive.svg')
s=p.read_text()
s=re.sub(r'<text id="wordmark"[^>]*>.*?</text>',outlines(sys.argv[1],"Proxx1ma",94,450,132,"#c1b19a"),s,count=1)
s=s.replace('<text x="450" y="51" font-size="12" letter-spacing="5" fill="#8d7e6a">THE ARCHIVE  /  I</text>',outlines(sys.argv[2],"The Archive / I",25,450,53,"#8d7e6a").replace('id="wordmark"','id="archive-title"'))
p.write_text(s)
