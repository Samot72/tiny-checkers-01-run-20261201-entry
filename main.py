import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
F="abcdefgh"
def post(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as x:return json.load(x)
 except Exception:return None
S=[-1]*128;J=[-1]*128
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for d,(dr,df) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:S[i*4+d]=a*4+(b>>1)
  a+=dr;b+=df
  if 0<=a<8 and 0<=b<8:J[i*4+d]=a*4+(b>>1)
V=[0,100,260,100,260]
def jp(b,i,p,pa,cp,C,D):
 m=0
 for d in D:
  j=S[i*4+d];k=J[i*4+d]
  if j<0 or k<0 or not b[j] or (b[j]>2)==(p>2) or b[k]:continue
  q=b[j];b[j]=0;b[i]=0;b[k]=p
  if p==1 and k>27 or p==3 and k<4:C.append((pa+(k,),cp+(j,)))
  else:jp(b,k,p,pa+(k,),cp+(j,),C,D)
  b[k]=0;b[i]=p;b[j]=q;m=1
 if not m and len(pa)>1:C.append((pa,cp))
def gen(b,s):
 C=[]
 for i,p in enumerate(b):
  if p and (p>2)==s:jp(b,i,p,(i,),(),C,range(4) if p%2==0 else range(2) if p==1 else range(2,4))
 if C:return C
 Q=[]
 for i,p in enumerate(b):
  if p and (p>2)==s:
   for d in (range(4) if p%2==0 else range(2) if p==1 else range(2,4)):
    j=S[i*4+d]
    if j>=0 and not b[j]:Q.append(((i,j),()))
 return Q
def ap(b,m):
 pa,cp=m;p=b[pa[0]];b[pa[0]]=0
 for j in cp:b[j]=0
 if p==1 and pa[-1]>27:p=2
 elif p==3 and pa[-1]<4:p=4
 b[pa[-1]]=p
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+i//4*6+(10 if i<4 else 0)
  elif p==2:s+=260+max(0,6-abs(i//4*2-7)-abs(((i%4)*2+i//4%2)*2-7))
  elif p==3:s-=100+(7-i//4)*6+(10 if i>27 else 0)
  elif p==4:s-=260+max(0,6-abs(i//4*2-7)-abs(((i%4)*2+i//4%2)*2-7))
 n=sum(1 for p in b if p)
 return s+s*(24-n)//48
TT={};HS=[[0]*32 for _ in range(32)];KI=[[None]*2 for _ in range(64)]
N=0;NB=20000
class A(Exception):pass
def qs(b,s,a,be):
 global N;N+=1
 if N>NB:raise A
 t=ev(b)
 if s:t=-t
 if t>=be:return be
 if t>a:a=t
 ms=gen(b,s)
 if not ms:return -9999
 if not ms[0][1]:return a
 ms.sort(key=lambda m:-sum(V[b[j]] for j in m[1]))
 for m in ms:
  c=list(b);ap(c,m);v=-qs(c,1-s,-be,-a)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,s,d,a,be,pl):
 global N;N+=1
 if N>NB:raise A
 if d<=0:return qs(b,s,a,be)
 k=(bytes(b),s);e=TT.get(k);tm=None
 if e and e[0]>=d:
  tm=e[3];v=e[1]
  if e[2]==0:return v
  if e[2]==1 and v>a:a=v
  elif e[2]==2 and v<be:be=v
  if a>=be:return v
 ms=gen(b,s)
 if not ms:return -10000+pl
 ms.sort(key=lambda m:(m!=tm,-sum(V[b[j]] for j in m[1]),m not in KI[pl],-HS[m[0][0]][m[0][-1]]))
 bv=-10**9;bm=ms[0];fl=2
 for m in ms:
  c=list(b);ap(c,m);v=-sr(c,1-s,d-1,-be,-a,pl+1)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=be:
   if not m[1]:KI[pl][1]=KI[pl][0];KI[pl][0]=m;HS[m[0][0]][m[0][-1]]+=d*d
   fl=1;break
 else:fl=0
 TT[k]=(d,bv,fl,bm)
 return bv
def root(b,s,d,ms):
 a=-10**9;bm=ms[0]
 k=(bytes(b),s);e=TT.get(k);tm=e[3] if e else None
 ms.sort(key=lambda m:(m!=tm,-sum(V[b[j]] for j in m[1]),-HS[m[0][0]][m[0][-1]]))
 for m in ms:
  c=list(b);ap(c,m);v=-sr(c,1-s,d-1,-10**9,-a,1)
  if v>a:a=v;bm=m
 return bm
def think(b,s):
 global N,HS,KI
 ms=gen(b,s)
 if len(ms)<2:return ms[0]
 N=0;TT.clear();HS=[[0]*32 for _ in range(32)];KI=[[None]*2 for _ in range(64)];bm=ms[0];d=1
 while d<32:
  try:bm=root(b,s,d,ms)
  except A:break
  d+=1
 return bm
def nm(i):
 r=i//4;return F[(i%4)*2+r%2]+str(r+1)
def bd(t):return [{'.':0,'b':1,'B':2,'w':3,'W':4}[c] for c in t.split()[0]]
while True:
 g=post("/game",{})
 if not g or g.get("status")=="done":break
 while g and g.get("status")=="your_move":
  s=0 if g["colour"]=="black" else 1
  b=bd(g["position"]);lg=g["legal_moves"]
  m=think(b,s);mv="".join(nm(i) for i in m[0])
  if mv not in lg:mv=lg[0]
  h=post("/move",{"game":g["game"],"move":mv})
  if not h:
   for x in lg:
    if x!=mv:
     h=post("/move",{"game":g["game"],"move":x})
     if h:break
  g=h
  if g is None:sys.exit(1)
 print(g['game'],g.get('outcome'),file=sys.stderr)
