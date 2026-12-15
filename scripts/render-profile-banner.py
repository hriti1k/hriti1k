from PIL import Image, ImageDraw, ImageFont
import re, random, math
from pathlib import Path
s=Path('animations/developer-banner.svg').read_text()
pixels=[]
for x,y,w,h,o in re.findall(r'<rect x="(\d+)" y="(\d+)" width="(7|12)" height="(7|12)" rx="[^"]+" fill="#00e58b"(?: opacity="([^"]+)")?',s):
    pixels.append((int(x),int(y),int(w),int(h),float(o or 1)))
pixels=[p for p in pixels if p[2]==12]
portrait="""000000000000000000000aaa000000000000000000000000
000000000000000555677789889900000000000000000000
000000000000096666664556567776780000000000000000
000000000000976776656543544555467000000000000000
000000000009977766545543323243445800000000000000
00000000000a966554344334444233566579000000000000
0000000000aa765433333443443224336669900000000000
0000000000ba664432222353221244423545800000000000
000000000098643222124333221233333444680000000000
000000000075532223223321132143233344660000000000
000000000074442223323322322233332233760000000000
000000000073333223345444233233432245580000000000
0000000000742232233465442433222332335a0000000000
0000000000732233555446644554544322227b0000000000
0000000000a332347aa9abaaaa9aa9753236bb0000000000
0000000000053249bcccddcccddddcbb6347b00000000000
000000000009338ddcccccdddcbaabdda349b00000000000
00000000000a45cdca8779bcb8657abdc55ab00000000000
00000000000a47ddba9767acb8779abcd77b000000000000
00000000000b58dca86677adc977489cd88b000000000000
00000000000b68dca97799bcdb998acddbbb000000000000
00000000000b99edcba9abcdddcbbbcdedcb000000000000
00000000000abcddcccccddddddddddedcdc000000000000
00000000000accdddddddcddddddddeddcbc000000000000
000000000000cadddddddc99a8ccddedddcd000000000000
000000000000bbdddddddb9898bddddddcdd000000000000
000000000000cccddddddc9888bddddddcd0000000000000
0000000000000ccccccca999aaaabcdddbc0000000000000
0000000000000cacccca778888879ccccbb0000000000000
000000000000007cccca89abbbbbaccccb00000000000000
000000000000006bcccbbba878bcbcccbb00000000000000
0000000000000008cccbbbbbabcccccbc000000000000000
0000000000000007bbbbccccccdccbbbd000000000000000
0000000000000000cba99999999877ac0000000000000000
0000000000000000cca75445555449cd0000000000000000
0000000000000000bdca96433336abcd0000000000000000
0000000000000005adcbba97668acccd0000000000000000
0000000000000065adccccba9abcddcdd000000000000000
0000000000000764cdccccbbbccccccdce50000000000000
00000000000a9754ccdccccbccccccdcce53400000000000
000000000bbb9544dacccccbbbcccccbde53444000000000
0000000dcb864333dbaccccbbbcccccaee43344430000000
00000ccb74233333cd9bccccccccccbcfd43343343300000
000cba7322333332bfaabccccccccbaefd43333333332000
0eca742222333332afdaaccccccccbbffd43333334333300
b9643222233333329efbabcccccccbdefd43334433233300
44332222333333228efdaabcccccccdcdd43333332233300
33322222223332228effcbcccdddcddccd43333322333330
33222222212322228eecdccdddccdeeccb43333333333330
32222233222222227ecadeddddccdfeddb43333333333330
32222222232222226dbbcdedccccceeddc43333333332333
32332222222222225bbdcdefdccceeeeec33333333332333
33332222222222324cdddddeedcdeeeeec43333333332333"""
for y,row in enumerate(portrait.splitlines()):
    for x,c in enumerate(row):
        v=int(c,16)
        if v:
            pixels.append((12+x*5,20+y*5,4,4,v/15))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',17)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',13)
lines=['import java.util.*;','public class Developer {','  String name = "Hritik Kumar";','  void build() {','    learn(); solve(); create();','  }','}']
rng=random.Random(42)
delays=[rng.random() for p in pixels]
frames=[]
for f in range(72):
    im=Image.new('RGB',(850,320),(5,3,3));d=ImageDraw.Draw(im)
    for j in range(11):
        line=lines[(j+f//4)%len(lines)]
        for col in range(2):
            a=max(0,min(1,(30-f)/14))
            if a and j<=f+2:
                d.text((18+col*425,12+j*27),line,font=small,fill=(int(235*a),int(45*a),int(55*a)))
    for (x,y,w,h,o),delay in zip(pixels,delays):
        a=max(0,min(1,(f-16-delay*20-(8 if w==12 else 0))/9))
        if a:d.rectangle((x,y,x+w-1,y+h-1),fill=(int(255*a*o),int(100*a*o**2),int(105*a*o**2)))
    if f>=43:
        d.text((300,180),'Aspiring Software Engineer',font=font,fill='#e6edf3')
        d.text((300,207),'Java & Full Stack Developer',font=font,fill='#e6edf3')
        d.text((300,242),'Greater Noida, India',font=small,fill='#ff3045')
    frames.append(im)
frames[0].save('animations/developer-banner.gif',save_all=True,append_images=frames[1:],duration=150,loop=0,optimize=True)
