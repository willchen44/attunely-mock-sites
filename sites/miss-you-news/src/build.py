"""Build ../index.html from src.html (inlines the 偵察官 SVG). --font also re-cuts ../news.woff to the page's characters
(needs fontTools and the full 宙黑體 Zev Hei TC F variable font, SIL OFL; set ZEVHEI to its path)."""
import os, re, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset
HERE=Path(__file__).resolve().parent
SITE=str(HERE.parent)+'/'
src=open(HERE/'src.html').read()
svg=open(HERE.parents[2]/'shared/cast/sprout.svg').read().strip()
out=src.replace('{{SPROUT}}',svg)
open(SITE+'index.html','w').write(out)
if '--font' in sys.argv:
    text=src.replace('{{SPROUT}}','')
    chars=set(c for c in text if ord(c)>=0x80) | set(chr(i) for i in range(0x20,0x7f)) | set('日一二三四五六七八九十０１２３４５６７８９')
    f=TTFont(os.environ.get('ZEVHEI', os.path.expanduser('~/attunely/ui-redesign/ad-studio/ugc-reel/engine-v3/fonts/ZevHeiTC/ZevHeiTC-F-VF.ttf')))
    opt=subset.Options(); opt.layout_features=['*']; opt.notdef_outline=True; opt.glyph_names=False
    sub=subset.Subsetter(opt); sub.populate(text=''.join(chars)); sub.subset(f)
    f=instancer.instantiateVariableFont(f,{'IDSP':0,'wght':(400,900),'wdth':(75,100)})
    f.flavor='woff'; f.save(SITE+'news.woff')
    print(len(chars),'chars')
