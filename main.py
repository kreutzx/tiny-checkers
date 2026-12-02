import json,os,sys,urllib.request
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh"
RC=[(i//4,(i%4)*2+(i//4)%2)for i in range(32)]
IX={c:i for i,c in enumerate(RC)}
D=[(1,1),(1,-1),(-1,1),(-1,-1)]
class X(Exception):pass
def post(p,b):
 q=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q)as r:return json.load(r)
def jmps(b,i,p,s):
 r,f=RC[i];k=p.isupper();foe="wW"if s=="b"else"bB";o=[]
 for dr,df in D:
  if not k and(dr>0)!=(s=="b"):continue
  m=IX.get((r+dr,f+df));l=IX.get((r+2*dr,f+2*df))
  if m is None or l is None:continue
  if b[m]in foe and b[l]==".":
   n=list(b);n[i]=".";n[m]="."
   cr=not k and(r+2*dr==7 if s=="b"else r+2*dr==0)
   n[l]=p.upper()if cr else p
   h=(300 if b[m].isupper()else 100)+(200 if cr else 0)
   if cr:o.append((n,[i,l],h))
   else:
    mo=jmps(n,l,p,s)
    if mo:
     for mb,mp,mh in mo:o.append((mb,[i]+mp,h+mh))
    else:o.append((n,[i,l],h))
 return o
def mvs(b,s):
 own="bB"if s=="b"else"wW";c=[]
 for i in range(32):
  if b[i]in own:c+=jmps(b,i,b[i],s)
 if c:return c
 o=[]
 for i in range(32):
  p=b[i]
  if p not in own:continue
  r,f=RC[i]
  for dr,df in D:
   if not p.isupper()and(dr>0)!=(s=="b"):continue
   j=IX.get((r+dr,f+df))
   if j is not None and b[j]==".":
    n=list(b);n[i]="."
    cr=not p.isupper()and(r+dr==7 if s=="b"else r+dr==0)
    n[j]=p.upper()if cr else p
    o.append((n,[i,j],200 if cr else 0))
 return o
AD=[0,3,6,10,15,21,28,0]
def ev(b):
 s=0
 for i in range(32):
  p=b[i]
  if p==".":continue
  r,f=RC[i];ce=3-int(abs(f-3.5))
  if p=="b":s+=100+AD[r]+ce+(5 if r==0 and 2<=f<=5 else 0)+(1 if f in(0,7)else 0)
  elif p=="w":s-=100+AD[7-r]+ce+(5 if r==7 and 2<=f<=5 else 0)+(1 if f in(0,7)else 0)
  elif p=="B":s+=292+2*ce+2*(3-int(abs(r-3.5)))
  else:s-=292+2*ce+2*(3-int(abs(r-3.5)))
 return s
nd=0;CAP=30000
def sr(b,s,d,a,be,nc):
 global nd;nd+=1
 if nd>CAP:raise X()
 ms=mvs(b,s)
 if not ms:return-100000-d
 if d<=0:
  if ms and ms[0][2]>0 and abs(ms[0][1][1]-ms[0][1][0])>5:d=1
  else:return ev(b)if s=="b"else-ev(b)
 ms.sort(key=lambda m:-m[2])
 bt=-10**9;nx="w"if s=="b"else"b"
 for nb,pt,h in ms:
  cp=h>0 and abs(pt[1]-pt[0])>5
  sc=0 if not cp and nc+1>=40 else-sr(nb,nx,d-1,-be,-a,0 if cp else nc+1)
  if sc>bt:bt=sc
  if bt>a:a=bt
  if a>=be:break
 return bt
def nm(i):
 r,f=RC[i];return F[f]+str(r+1)
def ch(pos,legal):
 global nd
 t=pos.split();b=list(t[0]);s=t[1];nc=int(t[2])
 by={"".join(nm(i)for i in pt):(nb,pt,h)for nb,pt,h in mvs(b,s)}
 cand=[x for x in legal if x in by]
 if not cand:return legal[0]
 if len(cand)==1:return cand[0]
 nx="w"if s=="b"else"b";bm=cand[0]
 for dep in(4,6,8,10,12,14):
  nd=0;cb=None;cs=-10**18
  try:
   for x in cand:
    nb,pt,h=by[x];cp=h>0 and abs(pt[1]-pt[0])>5
    w=-cs if cs>-10**17 else 10**9
    sc=-sr(nb,nx,dep,-10**9,w,0 if cp else nc+1)
    if sc>cs and w<10**9:sc=-sr(nb,nx,dep,-10**9,10**9,0 if cp else nc+1)
    if sc>cs:cs,cb=sc,x
  except X:
   break
  if cb:bm=cb
  if nd<CAP//3:continue
  if dep>=8:break
 return bm
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
