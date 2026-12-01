import os,json,urllib.request as u
A=[];J=[];NM=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);a=[];j=[];NM.append(chr(97+f)+str(r+1))
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  n=r+dr;m=f+df
  if 0<=n<8 and 0<=m<8:
   a.append(n*4+(m-(n&1))//2);lr=r+2*dr;lf=f+2*df;j.append(lr*4+(lf-(lr&1))//2 if 0<=lr<8 and 0<=lf<8 else -1)
  else:a.append(-1);j.append(-1)
 A.append(a);J.append(j)
V=[[0]*32 for _ in range(5)]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);V[1][i]=100+6*r;V[3][i]=100+6*(7-r);c=max(0,3-max(abs(r-3),abs(f-3)))*3;V[2][i]=250+c;V[4][i]=250+c
DR=[[],[0,1],[0,1,2,3],[2,3],[0,1,2,3]]
H=[[0]*32 for _ in range(32)]
N=0;BD=40000
class AB(Exception):pass
def jm(b,i,p,sd,pa,ca,out):
 mv=0
 for d in DR[p]:
  j=A[i][d]
  if j>=0 and b[j] and (b[j]-1)//2!=sd:
   l=J[i][d]
   if l>=0 and not b[l]:
    mv=1;q=b[j];b[j]=0;b[i]=0;b[l]=p
    if (p&1) and (l>>2)==(7 if sd==0 else 0):out.append((tuple(pa+[l]),tuple(ca+[j])))
    else:jm(b,l,p,sd,pa+[l],ca+[j],out)
    b[j]=q;b[i]=p;b[l]=0
 if not mv:out.append((tuple(pa),tuple(ca)))
def gc(b,sd):
 out=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==sd:
   for d in DR[p]:
    j=A[i][d]
    if j>=0 and b[j] and (b[j]-1)//2!=sd and J[i][d]>=0 and not b[J[i][d]]:jm(b,i,p,sd,[i],[],out);break
 return out
def gn(b,sd):
 c=gc(b,sd)
 if c:c.sort(key=lambda m:-len(m[1]));return c
 ms=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==sd:
   for d in DR[p]:
    j=A[i][d]
    if j>=0 and not b[j]:ms.append(((i,j),()))
 ms.sort(key=lambda m:(-((b[m[0][0]]&1) and (m[0][-1]>>2)==(7 if sd==0 else 0)),-H[m[0][0]][m[0][-1]]))
 return ms
def ev(b,sd):
 s=0;n=0;mb=0;mw=0
 for i,p in enumerate(b):
  if p:
   n+=1;s+=V[p][i] if p<3 else -V[p][i]
   for d in DR[p]:
    j=A[i][d]
    if j>=0:
     q=b[j]
     if not q:
      if p<3:mb+=1
      else:mw+=1
     elif (q-1)//2!=(p-1)//2 and J[i][d]>=0 and not b[J[i][d]]:
      if p<3:mb+=1
      else:mw+=1
 s+=(5+(24-n)//8)*(mb-mw)
 return s if sd==0 else -s
def ap(b,m,sd):
 pa,ca=m;p=b[pa[0]];b[pa[0]]=0;cp=[]
 for x in ca:cp.append(b[x]);b[x]=0
 q=p+1 if (p&1) and (pa[-1]>>2)==(7 if sd==0 else 0) else p
 b[pa[-1]]=q;return(p,cp)
def un(b,m,sd,z):
 pa,ca=m;p,cp=z;b[pa[-1]]=0;b[pa[0]]=p
 for x,v in zip(ca,cp):b[x]=v
def qs(b,sd,al,be,qd):
 global N;N+=1
 if N>BD:raise AB
 c=gc(b,sd)
 if not c:
  for i,p in enumerate(b):
   if p and (p-1)//2==sd:
    for d in DR[p]:
     if A[i][d]>=0 and not b[A[i][d]]:
      st=ev(b,sd);return be if st>=be else (al if al>st else st)
  return -100000-qd
 st=ev(b,sd)
 if st>=be:return be
 if st>al:al=st
 if qd>=8:return al
 for m in c:
  z=ap(b,m,sd);s=-qs(b,1-sd,-be,-al,qd+1);un(b,m,sd,z)
  if s>al:al=s
  if al>=be:return be
 return al
def sr(b,sd,dep,al,be):
 global N;N+=1
 if N>BD:raise AB
 if dep<=0:return qs(b,sd,al,be,0)
 ms=gn(b,sd)
 if not ms:return -100000-dep
 bs=-1000000
 for m in ms:
  z=ap(b,m,sd);s=-sr(b,1-sd,dep-1,-be,-al);un(b,m,sd,z)
  if s>bs:bs=s
  if s>al:al=s
  if al>=be:H[m[0][0]][m[0][-1]]+=dep*dep;break
 return bs
def rt(b,sd):
 ms=gn(b,sd)
 if not ms:return None
 if len(ms)==1:return ms[0]
 global N;N=0;best=ms[0]
 for dep in range(1,31):
  try:
   al=-1000000;be=1000000;cb=ms[0];cs=-1000000
   for m in ms:
    z=ap(b,m,sd);s=-sr(b,1-sd,dep-1,-be,-al);un(b,m,sd,z)
    if s>cs:cs=s;cb=m
    if s>al:al=s
   best=cb;ms.remove(cb);ms.insert(0,cb)
  except AB:break
 return best
def ps(st):
 a=st.split();return['.bBwW'.find(c) for c in a[0]],0 if a[1]=='b' else 1
U=os.environ['MAKEFUN_ENV_URL']
def post(p,o):
 r=u.Request(U+p,data=json.dumps(o).encode(),method='POST')
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception:return None
while True:
 g=post('/game',{})
 if not g or g.get('status')=='done':break
 while g.get('status')=='your_move':
  b,sd=ps(g['position']);m=rt(b,sd)
  if m is None:post('/resign',{'game':g['game']});break
  r=post('/move',{'game':g['game'],'move':''.join(NM[i] for i in m[0])})
  if r is None:r=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
  if r is None:post('/resign',{'game':g['game']});break
  g=r
