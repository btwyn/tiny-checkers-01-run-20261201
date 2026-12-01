import json,os,sys,urllib.request
U=os.environ.get('MAKEFUN_ENV_URL') or sys.exit(1)
F=[0]*32;R=[0]*32
for i in range(32):
 R[i]=i//4;F[i]=(i%4)*2+(i//4&1)
ST=[[] for _ in range(32)];JM=[[] for _ in range(32)]
for i in range(32):
 for a,b in((1,1),(-1,1),(1,-1),(-1,-1)):
  f=F[i]+a;r=R[i]+b
  if 0<=f<8 and 0<=r<8:
   j=r*4+((f^(r&1))//2);ST[i].append(j)
   f+=a;r+=b
   if 0<=f<8 and 0<=r<8:JM[i].append((j,r*4+((f^(r&1))//2)))
V=[[0]*32 for _ in range(5)]
for i in range(32):
 V[1][i]=100+R[i]**2//2;V[3][i]=100+(7-R[i])**2//2;V[2][i]=V[4][i]=250+6-abs(F[i]-3)-abs(R[i]-3)
def jp(b,s,i,p,o,pa):
 f=0
 for q,l in JM[i]:
  v=b[q]
  if v and b[l]==0 and (v<3)!=(s==1) and (p%2==0 or (R[l]-R[i])*s>0):
   f=1;b[q]=0;b[i]=0;b[l]=p
   if p&1 and (R[l]==7 if s==1 else R[l]==0):o.append(pa+(l,))
   else:jp(b,s,l,p,o,pa+(l,))
   b[l]=0;b[i]=p;b[q]=v
 if not f and len(pa)>1:o.append(pa)
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s==1):jp(b,s,i,p,c,(i,))
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s==1):
   for j in ST[i]:
    if b[j]==0 and (p%2==0 or (R[j]-R[i])*s>0):m.append((i,j))
 return m
def ap(b,pa):
 n=b[:];p=n[pa[0]];n[pa[0]]=0
 for a,c in zip(pa,pa[1:]):
  if abs(R[c]-R[a])==2:
   mr=(R[a]+R[c])//2;mf=(F[a]+F[c])//2;n[mr*4+((mf^(mr&1))//2)]=0
 n[pa[-1]]=p
 if p&1 and (R[pa[-1]]==7 if p<3 else R[pa[-1]]==0):n[pa[-1]]=p+1
 return n
def ev(b):
 t=0;n=0;mb=0;mw=0
 for i,p in enumerate(b):
  if p:
   n+=1;t+=V[p][i] if p<3 else -V[p][i]
   s=1 if p<3 else -1
   for j in ST[i]:
    if b[j]==0 and (p%2==0 or (R[j]-R[i])*s>0):
     if p<3:mb+=1
     else:mw+=1
 return t+t*(24-n)//32+(mb-mw)*(5+(24-n)//8)
N=[0];TT={};H={};KL={};BD=40000
class X(Exception):pass
def qs(b,s,al,be,q,pl):
 N[0]+=1
 if N[0]>BD:raise X
 st=ev(b)*s
 if st>=be:return be
 if st>al:al=st
 if q<=0:return al
 ms=gn(b,s)
 if not ms:return -10000+pl
 if len(ms[0])<3:return al
 for m in sorted(ms,key=lambda m:-len(m)):
  v=-qs(ap(b,m),-s,-be,-al,q-1,pl+1)
  if v>al:al=v
  if al>=be:return be
 return al
def sr(b,s,d,al,be,pl):
 N[0]+=1
 if N[0]>BD:raise X
 k=(bytes(b),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 if d<=0:return qs(b,s,al,be,8,pl)
 ms=gn(b,s)
 if not ms:return -10000+pl
 a0=al;bv=-10**9;bm=ms[0]
 ms.sort(key=lambda m:(-len(m),-(b[m[0]]&1 and R[m[-1]]==(7 if s==1 else 0)),-H.get(m,0)))
 if e and e[3] in ms:ms.remove(e[3]);ms=[e[3]]+ms
 k=KL.get(pl)
 if k and k in ms:ms.remove(k);ms.insert(1,k)
 for m in ms:
  v=-sr(ap(b,m),-s,d-1,-be,-al,pl+1)
  if v>bv:bv=v;bm=m
  if v>al:al=v
  if al>=be:H[m]=H.get(m,0)+d*d;KL[pl]=m;break
 TT[k]=(d,bv,0 if a0<bv<be else 1 if bv>=be else 2,bm)
 return bv
def rt(b,s,ms):
 if len(ms)==1:return ms[0]
 bm=ms[0];N[0]=0
 for d in range(1,40):
  try:
   al=-10**9;cu=ms[0]
   for m in ms:
    v=-sr(ap(b,m),-s,d-1,-10**9,-al,1)
    if v>al:al=v;cu=m
   bm=cu;ms.remove(cu);ms.insert(0,cu)
   if N[0]>BD:break
  except X:break
 return bm
def post(p,bo):
 q=urllib.request.Request(U+p,data=json.dumps(bo).encode(),headers={'content-type':'application/json'})
 with urllib.request.urlopen(q) as r:return json.load(r)
def ix(n):
 f=ord(n[0])-97;r=int(n[1])-1;return r*4+((f^(r&1))//2)
def nm(i):return 'abcdefgh'[F[i]]+str(R[i]+1)
def ps(p):
 b=[0]*32
 for i,c in enumerate(p.split()[0]):b[i]={'b':1,'B':2,'w':3,'W':4}.get(c,0)
 return b,1 if p.split()[1]=='b' else -1
cg=[0]
while True:
 g=post('/game',{})
 if g['status']=='done':break
 if g['game']!=cg[0]:cg[0]=g['game'];TT.clear();H.clear();KL.clear()
 while g['status']=='your_move':
  b,s=ps(g['position']);lg=g['legal_moves']
  ms=[tuple(ix(x) for x in (m[i:i+2] for i in range(0,len(m),2))) for m in lg]
  try:ch=rt(b,s,ms)
  except Exception:ch=ms[0]
  mv=''.join(nm(i) for i in ch)
  try:g=post('/move',{'game':g['game'],'move':mv})
  except Exception:
   for m in lg:
    try:g=post('/move',{'game':g['game'],'move':m});break
    except Exception:continue
   else:
    try:post('/resign',{'game':g['game']})
    except Exception:pass
    break
