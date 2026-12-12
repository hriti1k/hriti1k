import os,json,urllib.request,base64,datetime,math
from pathlib import Path
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parents[1]; A=ROOT/'animations'; A.mkdir(exist_ok=True)
def text(x,y,s,size=20,fill='#ecfdf5',anchor='middle',extra=''):
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" {extra}>{escape(str(s))}</text>'
def panel(name,h,body):
 s=f'''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{h}" viewBox="0 0 800 {h}"><defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#030907"/><stop offset=".5" stop-color="#103426"/><stop offset="1" stop-color="#030907"/></linearGradient><linearGradient id="shine"><stop stop-color="#10b981"/><stop offset=".5" stop-color="#ffffff"/><stop offset="1" stop-color="#34d399"/><animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0;-1 0" dur="4s" repeatCount="indefinite"/></linearGradient><radialGradient id="orb"><stop stop-color="#34d399"/><stop offset="1" stop-color="#03281c"/></radialGradient></defs><rect x="1" y="1" width="798" height="{h-2}" rx="18" fill="url(#bg)" stroke="#236449"/><g font-family="Verdana, sans-serif">{body}</g></svg>'''; (A/name).write_text(s)
def title(s,y=38):return text(400,y,s,23,'url(#shine)')
def ring(cx,cy,r,ry,d):return f'<g><ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{ry}" fill="none" stroke="#34d399" stroke-opacity=".65"/><circle cx="{cx+r}" cy="{cy}" r="5" fill="#d1fae5"/><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="{d}s" repeatCount="indefinite"/></g>'
def orb(cx,cy,label):return f'<circle cx="{cx}" cy="{cy}" r="55" fill="url(#orb)" stroke="#6ee7b7"><animate attributeName="r" values="55;59;55" dur="3s" repeatCount="indefinite"/></circle>'+text(cx,cy+12,label,34)+ring(cx,cy,105,35,6)+ring(cx,cy,90,48,9)+ring(cx,cy,115,22,12)
def card(x,y,w,h):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#092218" stroke="#236449"/>'
panel('hrivex.svg',340,title('FEATURED PROJECT')+orb(400,155,'AI')+title('HRIVEX AI',275)+text(400,303,'Think. Create. Explore.',15,'#a7f3d0')+text(400,325,'Node.js  •  JavaScript  •  Supabase  •  Generative AI',13,'#6ee7b7'))
b=title('DEVELOPER IDENTITY SYSTEM')+orb(400,145,'</>')+title('HRITIK KUMAR',255)+text(400,280,'DEVELOPER  •  CREATOR  •  INNOVATOR',13,'#6ee7b7')+card(35,300,730,245)+text(55,325,'●  ●  ●   hritik@developer ~ /identity',13,'#6ee7b7','start')
for i,(cmd,out) in enumerate([('whoami','Hritik Kumar'),('load --skills','Java | DSA | SQL | Web Development'),('launch --project','HRIVEX AI'),('check --availability','Open to Internship Opportunities')]):
 y=355+i*45;b+=text(55,y,'$ '+cmd,15,'#6ee7b7','start')+text(75,y+20,out,14,'#ecfdf5','start',f'opacity="1"')
 # reveal overlay shrinks across command/output pair
 b+=f'<rect x="52" y="{y-16}" width="690" height="39" fill="#092218" opacity="0"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{(i+1)*.12};{(i+1)*.12+.02};1" dur="12s" repeatCount="indefinite"/></rect>'
b+='<rect x="45" y="100" width="710" height="2" fill="#6ee7b7" opacity=".5"><animate attributeName="y" values="65;235;65" dur="4s" repeatCount="indefinite"/></rect>'
panel('identity.svg',565,b)
b=title('LEARN • BUILD • EVOLVE')+'<path d="M65 80V395" stroke="#236449" stroke-width="3"/><circle cx="65" cy="80" r="5" fill="#a7f3d0"><animate attributeName="cy" values="80;395;80" dur="5s" repeatCount="indefinite"/></circle>'
for i,(year,head,desc) in enumerate([('2024','The Beginning','Started B.Tech in Computer Science & Engineering'),('2025','Building the Foundation','Java, programming, DSA & Cloud Computing'),('2026','From Ideas to Reality','HRIVEX AI, full-stack development & personal projects'),('NEXT','Future Software Engineer','Internships, advanced development & campus placement')]):
 y=65+i*85;b+=card(90,y,675,75)+f'<circle cx="65" cy="{y+37}" r="7" fill="#34d399"><animate attributeName="r" values="6;10;6" dur="2s" repeatCount="indefinite"/></circle>'+text(110,y+19,year,12,'#6ee7b7','start')+text(110,y+41,head,20,'url(#shine)','start')+text(110,y+61,desc,14,'#a7f3d0','start')
panel('journey.svg',435,b+text(400,423,'THE JOURNEY CONTINUES...',12,'#6ee7b7'))
panel('internship.svg',145,title('OPEN TO INTERNSHIPS',55)+'<circle cx="220" cy="48" r="7" fill="#34d399"><animate attributeName="opacity" values="1;.25;1" dur="1.5s" repeatCount="indefinite"/></circle>'+text(400,90,'Ready to learn, build and contribute.',17,'#a7f3d0')+text(400,120,'Software Engineering  •  Java  •  Full Stack',14,'#6ee7b7'))
def request(url,headers=None,data=None):
 with urllib.request.urlopen(urllib.request.Request(url,headers=headers or {},data=data),timeout=25) as r:return json.load(r)
def pending(name,heading,msg):
 if not (A/name).exists():panel(name,170,title(heading)+text(400,95,msg,16,'#a7f3d0')+text(400,130,'Awaiting verified data',13,'#6ee7b7'))
def github():
 token=os.environ.get('GITHUB_TOKEN');
 if not token:return
 q='query { user(login:"hriti1k") { contributionsCollection { contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } } } } }'
 data=request('https://api.github.com/graphql',{'Authorization':'Bearer '+token,'Content-Type':'application/json','User-Agent':'emerald-profile'},json.dumps({'query':q}).encode()); cal=data['data']['user']['contributionsCollection']['contributionCalendar']; days=[d for w in cal['weeks'] for d in w['contributionDays']]; recent=days[-30:]; vals=[d['contributionCount'] for d in recent]; mx=max(vals+[1]); b=title('3D CONTRIBUTION MATRIX')+orb(400,120,'GH')+text(400,207,'LAST 30 DAYS • DAILY CONTRIBUTIONS',13,'#6ee7b7'); points=[]
 for i,v in enumerate(vals):
  x=38+i*24;y=355;h=v/mx*120; points.append(f'{x+8},{y-h-8}');b+=f'<g><path d="M{x} {y}v{-h}h15v{h}Z" fill="#10b981"/><path d="M{x+15} {y}l6 -5v{-h}l-6 5Z" fill="#064e3b"/><path d="M{x} {y-h}l6 -5h15l-6 5Z" fill="#a7f3d0"/><animateTransform attributeName="transform" type="translate" values="0 12;0 0" dur=".7s" begin="{i*.06}s" fill="freeze"/></g>'
 b+=f'<polyline points="{" ".join(points)}" fill="none" stroke="#a7f3d0" stroke-width="2"/><rect x="30" y="220" width="2" height="140" fill="#6ee7b7"><animate attributeName="x" values="30;765;30" dur="7s" repeatCount="indefinite"/></rect>'+text(400,390,f"{sum(vals)} contributions  •  {sum(v>0 for v in vals)} active days",18)+text(400,420,f"{cal['totalContributions']} contributions in calendar year window",14,'#a7f3d0');panel('matrix.svg',445,b)
def waka():
 key=os.environ.get('WAKATIME_API_KEY');
 if not key:return
 headers={'Authorization':'Basic '+base64.b64encode((key+':').encode()).decode(),'User-Agent':'emerald-profile'}; end=datetime.date.today();start=end-datetime.timedelta(days=6);data=request(f'https://wakatime.com/api/v1/users/current/summaries?start={start}&end={end}',headers)['data']; vals=[d['grand_total']['total_seconds'] for d in data];mx=max(vals+[1]);total=sum(vals);b=title('WEEKLY CODING STATISTICS')+text(400,75,f'{int(total//3600)}h {int(total%3600//60)}m  •  Last 7 days',20)
 for i,d in enumerate(data):
  x=75+i*100;h=vals[i]/mx*110;b+=f'<rect x="{x}" y="{210-h}" width="50" height="{h}" rx="4" fill="#34d399"><animate attributeName="height" from="0" to="{h}" dur="1s" fill="freeze"/><animate attributeName="y" from="210" to="{210-h}" dur="1s" fill="freeze"/></rect>'+text(x+25,235,d['range']['date'][5:],12,'#a7f3d0')
 panel('weekly.svg',260,b); langs={}
 for d in data:
  for l in d.get('languages',[]):langs[l['name']]=langs.get(l['name'],0)+l['total_seconds']
 b=title('LANGUAGES IN ACTION');den=sum(langs.values()); rows=sorted(langs.items(),key=lambda x:-x[1])[:6]
 for i,(n,v) in enumerate(rows):
  y=75+i*48;p=v/den*100 if den else 0;b+=text(40,y,n,15,'#ecfdf5','start')+text(760,y,f'{p:.1f}%',14,'#a7f3d0','end')+f'<rect x="40" y="{y+9}" width="720" height="8" rx="4" fill="#164e3b"/><rect x="40" y="{y+9}" width="{7.2*p}" height="8" rx="4" fill="#34d399"><animate attributeName="width" from="0" to="{7.2*p}" dur="2s" fill="freeze"/></rect>'
 if not rows:b+=text(400,90,'No recorded coding activity',16)
 panel('languages.svg',max(135,100+48*len(rows)),b)
for fn in (github,waka):
 try:fn()
 except Exception as e:print(fn.__name__, 'data unavailable:',type(e).__name__,getattr(e,'code',''))
for n,t in [('matrix.svg','3D CONTRIBUTION MATRIX'),('weekly.svg','WEEKLY CODING STATISTICS'),('languages.svg','LANGUAGES IN ACTION')]:pending(n,t,'Automatic update pending')
