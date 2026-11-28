from PIL import Image,ImageDraw
import random
from pathlib import Path
p=Path(__file__).parent
# Original hand-authored pixel silhouettes; palette-indexed, animated feet.
patterns={
'hero':['......oooo......','.....otttto.....','....otttttto....','....otssstto....','....otskssto....','.....osssso.....','....obbbbbo.....','...obbbgbbbo....','..oobbbgbbboo...','..osobbbboso....','...oobbbbbo.....','....obbbbbo.....','....obbobbo.....','....okkokko.....','...okko.okko....','................'],
'ghoul':['.....ooooo......','....ovvvvvo.....','...ovlvvlvo.....','...ovvvuvvo.....','....ovuuvo......','...ovvvvvvo.....','..ovvovvovvo....','.ovvoovvoovvo...','.ovo.ovvo.ovo...','.....ovvo.......','....ovvvvo......','....ov..vo......','...ovo..ovo.....','...oo....oo.....','................','................'],
'bat':['................','..o..........o..','.ovo........ovo.','ovvvo......ovvvo','ovvvvo.oo.ovvvvo','ovvvvvovvovvvvvo','.ovvvvvl lvvvvo.'.replace(' ', 'v'),'..ovvvvuvvvvvo..','...ooovvvvooo...','......ovvo......','.......oo.......','................','................','................','................','................'],
'knight':['.....oooooo.....','....ommmmmmo....','...ommmmmmmo....','...omokkommo....','...ommmmmmo.....','....oooooo......','..oommrrmmoo....','.omomrrrrmomo...','.omomrrrrmomo...','.omommmmmomo...','..oommmmmmoo....','....ommmmo......','....omo.omo.....','...ommo.ommo....','...ooo...ooo....','................'],
'gem':['................','.......oo.......','......occo......','.....occcco.....','....ocwcccco....','...ocwcccccco...','...occcccccco...','....occcccco....','.....occcco.....','......occo......','.......oo.......','................','................','................','................','................'],
'bolt':['................','................','...........o....','.........owo....','.......owgwo....','.....owggwo.....','...owggwo.......','..owgwo.........','...oo...........','................','................','................','................','................','................','................']}
pal={'o':'#141523','t':'#f3a65b','s':'#f6d5aa','k':'#35354b','b':'#4e698b','g':'#ffd36c','v':'#729c7d','l':'#e9fbac','u':'#b6d3aa','m':'#75829a','r':'#a8495a','c':'#59d6c4','w':'#fff1c2'}
for name,rows in patterns.items():
 im=Image.new('RGBA',(64,16)); d=ImageDraw.Draw(im)
 for f in range(4):
  for y,row in enumerate(rows):
   for x,c in enumerate(row):
    if c in pal:
     yy=y+ (1 if f%2 and y<12 and name in ['hero','ghoul','knight'] else 0)
     if name in ['hero','ghoul','knight'] and y>=12 and f%2: yy=max(12,y-(1 if (x<8)==(f==1) else 0))
     if name=='bat' and x not in range(6,10): yy=y+(f%2)*2
     if yy<16 and x<16:d.point((f*16+x,yy),fill=pal[c])
 im.save(p/(name+'.png'))
r=random.Random(43); im=Image.new('RGB',(128,128),'#202a32');d=ImageDraw.Draw(im)
for i in range(420):
 x,y=r.randrange(128),r.randrange(128);d.point((x,y),fill=r.choice(['#2b3940','#18232c','#344349']))
for x,y in [(14,20),(85,97),(110,38),(49,70)]:
 d.line((x,y,x+3,y-5,x+5,y-2),fill='#43594e',width=1);d.point((x+2,y-5),fill='#798b65')
im.save(p/'ground.png')
