import sys, glob
from PIL import Image
for ID in sys.argv[1:]:
    fs=sorted(glob.glob(f'/home/claude/refazer/final/{ID}/*.jpg'))
    ims=[Image.open(f).resize((432,540)) for f in fs]
    s=Image.new('RGB',(4*440,((len(ims)+3)//4)*548),'#777')
    for k,i in enumerate(ims): s.paste(i,((k%4)*440,(k//4)*548))
    s.save(f'/home/claude/refazer/final/_ver/{ID}.jpg',quality=85)
