import json,os,sys,urllib.request as u,random
R=[s//4 for s in range(32)]
F=[(s%4)*2+(s//4)%2 for s in range(32)]
D=[-1]*1024
S=[];J=[]
for s in range(32):
 r,f=R[s],F[s];a=[];b=[]
 for d,g in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+d,f+g
  if 0<=x<8 and 0<=y<8:
   t=x*4+y//2;a.append((t,d));x2,y2=r+2*d,f+2*g
   if 0<=x2<8 and 0<=y2<8:b.append((x2*4+y2//2,t,d));D[s*32+x2*4+y2//2]=t
 S.append(a);J.append(b)
P=[[0,2,5,9,14,20,28,0][R[s]]+(4 if 2<=R[s]<=5 and 2<=F[s]<=5 else 0)-(2 if F[s] in(0,7) else 0)+(5 if R[s]==0 else 0)for s in range(32)]
K=[8-2*(abs(F[s]-3)+abs(R[s]-3))for s in range(32)]
V=[[0]*32 for _ in range(5)]
for s in range(32):
 V[1][s]=100+P[s];V[2][s]=280+K[s];V[3][s]=-(100+P[31-s]);V[4][s]=-(280+K[31-s])
r=random.Random(42)
Z=[[r.getrandbits(64) for s in range(32)] for p in range(5)]
N=0;B=24000;T={};K2=[[None,None] for _ in range(64)];H=[0]*2048
class E(Exception):pass
def e(b,s):return sum(V[p][i]for i,p in enumerate(b))*(1-2*s)
def d(b,s,p,c,h,r):
 j=False
 for l,m,k in J[c]:
  if b[l]or(p&1 and k!=2-p):continue
  w=b[m]
  if not w or (w-1)//2==s:continue
  j=True;b[m]=0;b[c]=0;b[l]=p
  if p&1 and R[l]==(p==1)*7:r.append(h+(l,))
  else:d(b,s,p,l,h+(l,),r)
  b[m]=w;b[c]=p;b[l]=0
 if not j and len(h)>1:r.append(h)
def C(b,s,q):
 p=b[q]
 for l,m,k in J[q]:
  if b[l]or(p&1 and k!=2-p):continue
  if b[m]and(b[m]-1)//2!=s:break
 else:return []
 r=[];d(b,s,p,q,(q,),r);return r
def G(b,s):
 c=[];w=[]
 for q in range(32):
  p=b[q]
  if p and (p-1)//2==s:
   c+=C(b,s,q)
   for t,k in S[q]:
    if not b[t]and(p%2==0 or k==2-p):w.append((q,t))
 return c or w
def Y(b,h,m):
 n=b[:];p=n[m[0]];n[m[0]]=0;h^=Z[p][m[0]]
 for a,c in zip(m,m[1:]):
  if abs(R[c]-R[a])==2:
   w=D[a*32+c];q=n[w];n[w]=0;h^=Z[q][w]
 if p&1 and R[m[-1]]==(p==1)*7:p+=1
 n[m[-1]]=p;h^=Z[p][m[-1]]
 return n,h
def I(m):return abs(R[m[1]]-R[m[0]])==2
def W(b,h,s,d,a,o,p,c):
 global N
 N+=1
 if N>B:raise E
 if c>=40:return 0
 k=h^(Z[0][0] if s else 0)^(c<<32);t=T.get(k);u=None
 if t and t[0]>=d:
  _,f,v,u=t
  if f==0:return v
  if f==1 and v>=o:return v
  if f==2 and v<=a:return v
 if d<=0:return L(b,h,s,a,o,p,c)
 m=G(b,s)
 if not m:return -100000+p
 m.sort(key=lambda x:-(100000 if x==u else 1000 if I(x) else 900 if x==K2[p][0] else 890 if x==K2[p][1] else H[s*1024+x[0]*32+x[1]]))
 a0=a;w=-10**9;g=None
 for i,x in enumerate(m):
  n,hh=Y(b,h,x);y=0 if I(x) else c+1
  if i>=3 and d>=3 and not I(x):
   v=-W(n,hh,1-s,d-2,-a-1,-a,p+1,y)
   if v>a:v=-W(n,hh,1-s,d-1,-o,-a,p+1,y)
  else:v=-W(n,hh,1-s,d-1,-o,-a,p+1,y)
  if v>w:w=v;g=x
  if v>a:a=v
  if a>=o:
   if not I(x):
    if K2[p][0]!=x:K2[p][1]=K2[p][0];K2[p][0]=x
    H[s*1024+x[0]*32+x[1]]+=d*d
   break
 T[k]=(d,2 if w<=a0 else 1 if w>=o else 0,w,g)
 return w
def L(b,h,s,a,o,p,c):
 global N
 N+=1
 if N>B:raise E
 t=e(b,s)
 if t>=o:return o
 if t>a:a=t
 if p>40:return a
 m=G(b,s)
 if not m:return -100000+p
 if not I(m[0]):return a
 for x in m:
  n,hh=Y(b,h,x)
  v=-L(n,hh,1-s,-o,-a,p+1,0)
  if v>a:a=v
  if a>=o:break
 return a
def O(b,s,m,j):
 global N,T,K2,H
 T={};K2=[[None,None] for _ in range(64)];H=[0]*2048;N=0
 h=0
 for i,p in enumerate(b):
  if p:h^=Z[p][i]
 w=m[0];c={x:0 for x in m}
 for d in range(1,17):
  try:
   z=sorted(m,key=lambda x:-c[x]);uu=None;v=-10**9
   for i,x in enumerate(z):
    n,hh=Y(b,h,x);y=0 if I(x) else j+1
    if i:
     r=-W(n,hh,1-s,d-1,-v-1,-v,1,y)
     if r>v:r=-W(n,hh,1-s,d-1,-10**9,-v,1,y)
    else:r=-W(n,hh,1-s,d-1,-10**9,10**9,1,y)
    c[x]=r
    if r>v:v=r;uu=x
   w=uu
  except E:break
 return w
def q(n):return (int(n[1])-1)*4+(ord(n[0])-97)//2
def n(s):return chr(97+F[s])+str(R[s]+1)
def P(p,y):
 try:return json.load(u.urlopen(U+p,json.dumps(y).encode()))
 except:sys.exit(1)
U=os.environ["MAKEFUN_ENV_URL"]
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  t=g["position"].split();b=[".bBwW".find(c) for c in t[0]];s=0 if t[1]=="b" else 1;j=int(t[2])
  m=[tuple(q(y[i:i+2]) for i in range(0,len(y),2)) for y in g["legal_moves"]]
  w=m[0] if len(m)==1 else O(b,s,m,j)
  g=P("/move",{"game":g["game"],"move":"".join(n(x) for x in w)})
