import os,sys,json,urllib.request as R
V=[0,2,4,8,14,22,34,0];PM=[];J=[];SB=[];SW=[];SK=[]
for q in range(64):
 f=q&7;r=q>>3;j=[];a=[];b=[];c=[]
 for d,g in((1,1),(-1,1),(1,-1),(-1,-1)):
  x,y=f+d,r+g
  if 0<=x<8 and 0<=y<8:
   v=1<<(y*8+x);c.append(v);(a if g>0 else b).append(v);x+=d;y+=g
   if 0<=x<8 and 0<=y<8:j.append((v,1<<(y*8+x)))
 PM.append(V[r]+4-2*(f in(1,6))-4*(f in(0,7))+3*(r==0)+(r==1))
 J.append(tuple(j));SB.append(tuple(a));SW.append(tuple(b));SK.append(tuple(c))
ND=16000;NC=0;TT={};MT=10**5;IF=10**9;KL={}
def jmp(B,W,K,c,s,p,a,z,o):
 F=W if c else B;O=B|W;g=K&p;n=0
 for m,l in J[s]:
  q=l.bit_length()-1
  if not g and ((q>>3)-(s>>3))*(1 if c else -1)<=0:continue
  if F&m and not O&l:
   n=1
   if c:B2=(B&~p)|l;W2=W&~m
   else:W2=(W&~p)|l;B2=B&~m
   K2=K&~m;d=(not g)and(q>=56 if c else q<8)
   if g or d:K2=(K2&~p)|l
   if d:o.append((a+(q,),z|m))
   else:jmp(B2,W2,K2,c,q,l,a+(q,),z|m,o)
 if not n and z:o.append((a,z))
def gen(B,W,K,c):
 m=B if c else W;o=[];p=m
 while p:
  b=p&-p;p^=b;s=b.bit_length()-1;jmp(B,W,K,c,s,b,(s,),0,o)
 if o:return o
 O=B|W
 for p,S in((m&~K,SB if c else SW),(m&K,SK)):
  while p:
   b=p&-p;p^=b;s=b.bit_length()-1
   for l in S[s]:
    if not O&l:o.append(((s,l.bit_length()-1),0))
 return o
def appl(B,W,K,c,a,z):
 f=1<<a[0];t=1<<a[-1]
 if c:B2=(B&~f)|t;W2=W&~z
 else:W2=(W&~f)|t;B2=B&~z
 K2=K&~z;d=(K&f)==0 and(a[-1]>=56 if c else a[-1]<8)
 if (K&f)or d:K2=(K2&~f)|t
 return B2,W2,K2
def ev(B,W,K):
 s=175*((B&K).bit_count()-(W&K).bit_count())
 for M,D in((B&~K,1),(W&~K,-1)):
  m=M
  while m:
   b=m&-m;m^=b;q=b.bit_length()-1;s+=D*(100+PM[q if D>0 else q^56])
 return s
def ok(v,c):return v[1].bit_count()*100+500*(v[0][-1]>=56 if c else v[0][-1]<8)
def srch(B,W,K,c,d,a,b,p):
 global NC
 NC+=1
 if NC>ND:raise ValueError
 k=B|(W<<64)|(K<<128)|(c<<192);e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  elif e[1]==2:b=min(b,e[2])
  if a>=b:return e[2]
 m=gen(B,W,K,c)
 if not m:return -MT+p
 if d<=0:
  s=ev(B,W,K) if c else -ev(B,W,K)
  if s>=b:return b
  if s>a:a=s
  if not m[0][1]:return a
  for h,z in m:
   B2,W2,K2=appl(B,W,K,c,h,z);t=-srch(B2,W2,K2,not c,0,-b,-a,p+1)
   if t>a:
    a=t
    if a>=b:return b
  return a
 t=e[3] if e else None
 m.sort(key=lambda v:-((v[0]==t)*99999+ok(v,c)+(v[0] in KL.get(p,()))*50))
 y=-IF;w=None;a0=a
 for h,z in m:
  B2,W2,K2=appl(B,W,K,c,h,z);t=-srch(B2,W2,K2,not c,d-1,-b,-a,p+1)
  if t>y:y=t;w=h
  if y>a:
   a=y
   if a>=b:break
 f=2 if y<=a0 else 1 if y>=b else 0
 if a>=b and not z:
  q=KL.get(p,[])
  if h not in q:KL[p]=([h]+q)[:2]
 if len(TT)>2e5:TT.clear()
 TT[k]=(d,f,y,w)
 return y
def root(B,W,K,c,r=None):
 global NC
 if r is None:r=gen(B,W,K,c)
 if len(r)==1:return r[0][0]
 r.sort(key=lambda v:-ok(v,c));b=r[0][0];d=1;NC=0;KL.clear()
 while 1:
  try:
   n=b;s=-IF;a=-IF
   for h,z in r:
    B2,W2,K2=appl(B,W,K,c,h,z);t=-srch(B2,W2,K2,not c,d-1,-IF,-a,1)
    if t>s:s=t;n=h
    if t>a:a=t
   b=n
   d+=1
  except ValueError:break
 return b
def ppos(s):
 q=s.split();t=q[0][:32];B=W=K=0
 for i,ch in enumerate(t):
  if ch!=".":
   v=1<<((i//4)*8+2*(i%4)+((i//4)&1))
   if ch in"bB":B|=v
   else:W|=v
   if ch in"BW":K|=v
 return B,W,K,q[1:2]!=["w"]
def mstr(a):return "".join(chr(97+(s&7))+str((s>>3)+1) for s in a)
def pmv(m):return tuple((int(b)-1)*8+ord(a)-97 for a,b in zip(*[iter(m)]*2))
def post(u,d):
 q=R.Request(u,json.dumps(d).encode(),{"Content-Type":"application/json"})
 try:
  with R.urlopen(q) as r:return json.load(r)
 except Exception:return{"_e":1}
def env():
 U=os.environ.get("MAKEFUN_ENV_URL","")
 while 1:
  g=post(U+"/game",{})
  if "_e" in g or g.get("status")=="done":return
  while g.get("status")=="your_move":
   B,W,K,c=ppos(g["position"]);n=g["game"];r=[(p:=pmv(m),sum(1<<((x+y)//2) for x,y in zip(p,p[1:]))) for m in g.get("legal_moves") or[]]
   for v in [root(B,W,K,c,r)]+[a[0] for a in r]:
    g=post(U+"/move",{"game":n,"move":mstr(v)})
    if "_e" not in g:break
   else:g=post(U+"/resign",{"game":n})
if __name__=="__main__":
 if len(sys.argv)>1:print(mstr(root(*ppos(sys.argv[1]))))
 else:env()
