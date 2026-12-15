from PIL import Image, ImageDraw, ImageFont
import re, random, math
from pathlib import Path
s=Path('animations/developer-banner.svg').read_text()
pixels=[]
for x,y,w,h,o in re.findall(r'<rect x="(\d+)" y="(\d+)" width="(7|12)" height="(7|12)" rx="[^"]+" fill="#00e58b"(?: opacity="([^"]+)")?',s):
    pixels.append((int(x),int(y),int(w),int(h),float(o or 1)))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',17)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',13)
lines=['import java.util.*;','public class Developer {','  String name = "Hritik Kumar";','  void build() {','    learn(); solve(); create();','  }','}']
rng=random.Random(42)
delays=[rng.random() for p in pixels]
frames=[]
for f in range(72):
    im=Image.new('RGB',(850,320),(3,5,4));d=ImageDraw.Draw(im)
    for j in range(11):
        line=lines[(j+f//4)%len(lines)]
        for col in range(2):
            a=max(0,min(1,(30-f)/14))
            if a and j<=f+2:
                d.text((18+col*425,12+j*27),line,font=small,fill=(0,int(185*a),int(105*a)))
    for (x,y,w,h,o),delay in zip(pixels,delays):
        a=max(0,min(1,(f-16-delay*20-(8 if w==12 else 0))/9))
        if a:d.rectangle((x,y,x+w-1,y+h-1),fill=(0,int(229*a*o),int(139*a*o)))
    if f>=43:
        d.text((300,180),'Aspiring Software Engineer',font=font,fill='#e6edf3')
        d.text((300,207),'Java & Full Stack Developer',font=font,fill='#e6edf3')
        d.text((300,242),'Greater Noida, India',font=small,fill='#00e58b')
    frames.append(im)
frames[0].save('animations/developer-banner.gif',save_all=True,append_images=frames[1:],duration=140,loop=0,optimize=True)
