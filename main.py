import json,os,sys,urllib.request as w
E=os.environ.get('MAKEFUN_ENV_URL') or sys.exit(1)
F='abcdefgh'
def call(p,b):
 q=w.Request(E+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 try:
  with w.urlopen(q)as x:return json.load(x)
 except Exception:
  return None
T=[-1]*128;U=[-1]*128
for i in range(0,32):
 y=i//4;x=(i%4)*2+y%2
 for k,(dy,dx) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  a,b=y+dy,x+dx
  if 0<=a<8 and 0<=b<8:T[i*4+k]=a*4+(b>>1)
  a+=dy;b+=dx
  if 0<=a<8 and 0<=b<8:U[i*4+k]=a*4+(b>>1)
W=[0,100,260,100,260]
def caps(b,i,p,pa,cp,O,D):
 hit=0
 for d in D:
  j=T[i*4+d];t=U[i*4+d]
  if j<0 or t<0 or not b[j] or (b[j]>2)==(p>2) or b[t]:continue
  q=b[j];b[j]=0;b[i]=0;b[t]=p
  if p==1 and t>27 or p==3 and t<4:O.append((pa+(t,),cp+(j,)))
  else:caps(b,t,p,pa+(t,),cp+(j,),O,D)
  b[t]=0;b[i]=p;b[j]=q;hit=1
 if not hit and len(pa)>1:O.append((pa,cp))
def moves(b,s):
 M=[]
 for i,v in enumerate(b):
  if v and (v>2)==s:caps(b,i,v,(i,),(),M,range(4) if v%2==0 else range(2) if v==1 else range(2,4))
 if M:return M
 L=[]
 for i,v in enumerate(b):
  if v and (v>2)==s:
   for d in (range(4) if v%2==0 else range(2) if v==1 else range(2,4)):
    j=T[i*4+d]
    if j>=0 and not b[j]:L.append(((i,j),()))
 return L
def do(b,m):
 pa,cp=m;z=b[pa[0]];b[pa[0]]=0
 for q in cp:b[q]=0
 if z==1 and pa[-1]>27:z=2
 elif z==3 and pa[-1]<4:z=4
 b[pa[-1]]=z
def score(b):
 t=0
 for i,v in enumerate(b):
  if v==1:t+=100+i//4*6+(10 if i<4 else 0)
  elif v==2:t+=260+max(0,6-abs(i//4*2-7)-abs(((i%4)*2+i//4%2)*2-7))
  elif v==3:t-=100+(7-i//4)*6+(10 if i>27 else 0)
  elif v==4:t-=260+max(0,6-abs(i//4*2-7)-abs(((i%4)*2+i//4%2)*2-7))
 n=sum(1 for v in b if v)
 return t+t*(24-n)//48
TAB={};HIS=[[0]*32 for _ in range(32)];KIL=[[None]*2 for _ in range(64)]
USED=0;CAP=10000
class Stop(Exception):pass
def quiet(b,s,lo,hi):
 global USED;USED+=1
 if USED>CAP:raise Stop
 t=score(b)
 if s:t=-t
 if t>=hi:return hi
 if t>lo:lo=t
 ms=moves(b,s)
 if len(ms)==0:return -9999
 if not ms[0][1]:return lo
 ms.sort(key=lambda m:-sum(W[b[j]] for j in m[1]))
 for mv in ms:
  c=list(b);do(c,mv);v=-quiet(c,1-s,-hi,-lo)
  if v>=hi:return hi
  if v>lo:lo=v
 return lo
def deep(b,s,d,lo,hi,ply):
 global USED;USED+=1
 if USED>CAP:raise Stop
 if d<=0:return quiet(b,s,lo,hi)
 k=(bytes(b),s);e=TAB.get(k);tm=None
 if e is not None and e[0]>=d:
  v=e[1];tm=e[3]
  if not e[2]:return v
  if e[2]==1 and v>lo:lo=v
  elif e[2]==2 and v<hi:hi=v
  if lo>=hi:return v
 ms=moves(b,s)
 if len(ms)==0:return -10000+ply
 ms.sort(key=lambda m:(m!=tm,-sum(W[b[j]] for j in m[1]),m not in KIL[ply],-HIS[m[0][0]][m[0][-1]]))
 bm=ms[0];bv=-10**9;fl=2
 for mv in ms:
  c=list(b);do(c,mv);v=-deep(c,1-s,d-1,-hi,-lo,ply+1)
  if v>bv:bv=v;bm=mv
  if v>lo:lo=v
  if lo>=hi:
   if not mv[1]:KIL[ply][1]=KIL[ply][0];KIL[ply][0]=mv;HIS[mv[0][0]][mv[0][-1]]+=d*d
   fl=1
   break
 else:
  fl=0
 TAB[k]=(d,bv,fl,bm);return bv
def pick(b,s,d,ms):
 lo=-10**9;bm=ms[0]
 k=(bytes(b),s);e=TAB.get(k);tm=e[3] if e else None
 ms.sort(key=lambda m:(m!=tm,-sum(W[b[j]] for j in m[1]),-HIS[m[0][0]][m[0][-1]]))
 for mv in ms:
  c=list(b);do(c,mv);v=-deep(c,1-s,d-1,-10**9,-lo,1)
  if v>lo:lo=v;bm=mv
 return bm
def best(b,s):
 global USED,HIS,KIL
 ms=moves(b,s)
 if len(ms)==1:return ms[0]
 USED=0;TAB.clear();HIS=[[0]*32 for _ in range(32)];KIL=[[None]*2 for _ in range(64)];bm=ms[0];d=1
 while d<=31:
  try:bm=pick(b,s,d,ms)
  except Stop:break
  d=d+1
 return bm
def sq(i):
 y=i//4;return F[(i%4)*2+y%2]+str(y+1)
def parse(t):return [{'.':0,'b':1,'B':2,'w':3,'W':4}[c] for c in t.split()[0]]
while 1:
 g=call('/game',{})
 if not g or g.get('status')=='done':break
 while g and g.get('status')=='your_move':
  s=0 if g['colour']=='black' else 1
  b=parse(g['position']);lg=g['legal_moves']
  m=best(b,s);mv=''.join(sq(i) for i in m[0])
  if mv not in lg:
   mv=lg[0]
  h=call('/move',{'game':g['game'],'move':mv})
  if not h:
   for z in lg:
    if z!=mv:
     h=call('/move',{'game':g['game'],'move':z})
     if h:break
  g=h
  if g is None:
   sys.exit(1)
 print(g['game'],g.get('outcome'),file=sys.stderr)
