import json,os,urllib.request as U
E=os.getenv("MAKEFUN_ENV_URL")
SQ=[];ST=[];JP=[];NB=[];FB=[];FW=[];PM=[];PK=[]
def IX(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 else-1
for i in range(32):
 r,k=i//4,i%4;f=2*k+(r&1);SQ+=chr(97+f)+str(r+1),;st=[];jp=[];nb=fb=fw=0
 for d,(dr,df) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  s=IX(r+dr,f+df);s2=IX(r+2*dr,f+2*df);st.append(s);jp.append((s,s2) if s>=0 and s2>=0 else None)
  if s>=0:
   nb|=1<<s
   if d<2:fb|=1<<s
   else:fw|=1<<s
 ST+=st,;JP+=jp,;NB+=nb,;FB+=fb,;FW+=fw,
 c=6-abs(2*f-7);PM+=100+(0,3,7,13,21,32,46,0)[r]+2*c+6*(r==0),;PK+=170+3*c+4*(2<=r<=5),
def B(m):
 while m:b=m&-m;yield b.bit_length()-1;m^=b
def ev(st):
 bm,bk,wm,wk=st;o2=bm|bk|wm|wk;e=~o2;s=0
 for i in B(bm):s+=PM[i]+3*(e&FB[i]).bit_count()
 for i in B(bk):s+=PK[i]+3*(e&NB[i]).bit_count()
 for i in B(wm):s-=PM[31-i]+3*(e&FW[i]).bit_count()
 for i in B(wk):s-=PK[31-i]+3*(e&NB[i]).bit_count()
 return s+(100*(bm.bit_count()-wm.bit_count())+170*(bk.bit_count()-wk.bit_count()))*(24-o2.bit_count())//32
def gen(st,sd):
 o=2*sd;om,ok=st[o],st[o+1];occ=st[0]|st[1]|st[2]|st[3]
 far=7-7*sd;caps=[];steps=[]
 def cap(st,i,path,king):
  op=st[2-o]|st[3-o];occ=st[0]|st[1]|st[2]|st[3];moved=0
  for d in ((0,1),(2,3),(0,1,2,3))[2 if king else sd]:
   j=JP[i][d]
   if j and (op>>j[0])&1 and not (occ>>j[1])&1:
    moved=1;ns=st[:]
    if ns[2-o]>>j[0]&1:ns[2-o]^=1<<j[0]
    else:ns[3-o]^=1<<j[0]
    ns[o+king]=(ns[o+king]^(1<<i))|(1<<j[1])
    if not king and j[1]//4==far:
     ns[o]^=1<<j[1];ns[o+1]|=1<<j[1];caps.append((path+(j[1],),ns))
    else:cap(ns,j[1],path+(j[1],),king)
  if not moved and len(path)>1:caps.append((path,st))
 for pieces,king in ((om,0),(ok,1)):
  for i in B(pieces):
   cap(st,i,(i,),king)
   for d in ((0,1),(2,3),(0,1,2,3))[2 if king else sd]:
    s=ST[i][d]
    if s>=0 and not (occ>>s)&1:
     ns=st[:];ns[o+king]^=1<<i;ns[o+1 if not king and s//4==far else o+king]|=1<<s;steps+=((i,s),ns),
 return (caps,1) if caps else (steps,0)
INF=10**9;TT={};N=0;CAP=20000
class TO(Exception):pass
def srch(st,sd,d,a,b,nc,ply):
 global N
 if nc>=40:return 0
 N+=1
 if N>CAP:raise TO
 key=(*st,sd,nc>20 and nc or 0)
 ent=TT.get(key);tm=ent and ent[3]
 if ent and ent[0]>=d:
  _,val,fl,_=ent
  a=max(a,val) if fl==1 else a;b=min(b,val) if fl==2 else b
  if fl==0 or a>=b:return val
 moves,isc=gen(st,sd)
 if not moves:return -100000+ply
 if d<=0 and not isc:
  e=ev(st);return e if sd==0 else -e
 if d>2 and not isc and ply and st[2*sd]:
  v=-srch(st,sd^1,d-3,-b,-b+1,nc+1,ply+1)
  if v>=b:return v
 def sc(m):return (10**7 if tm==m[0] else 0)+(100000+1000*len(m[0])+3000*(st[3-2*sd].bit_count()-m[1][3-2*sd].bit_count()) if isc else 0)
 moves.sort(key=sc,reverse=True)
 best=-INF;a0=a
 for ix,m in enumerate(moves):
  v=-srch(m[1],sd^1,d-1,-a-1 if ix else -b,-a,0 if isc else nc+1,ply+1)
  if ix and a<v<b:v=-srch(m[1],sd^1,d-1,-b,-a,0 if isc else nc+1,ply+1)
  if v>best:best,bmv=v,m[0]
  if v>a:a=v
  if a>=b:break
 TT[key]=(d,best,2 if best<=a0 else (1 if best>=b else 0),bmv)
 return best
def pick(pos,legal):
 p=pos.split();sd=p[1]=="w";nc=int(p[2]);st=[0,0,0,0]
 for i,c in enumerate(p[0]):
  if c in "bBwW":st["bBwW".index(c)]|=1<<i
 moves,isc=gen(st,sd);lm=[]
 for m in moves:
  s="".join(SQ[x] for x in m[0])
  if s in legal:lm.append((s,m))
 if len(lm)<2:return lm[0][0] if lm else legal[0]
 global N,CAP,TT
 TT={};N=0
 np=(st[0]|st[1]|st[2]|st[3]).bit_count()
 CAP=9000+max(0,14-np)*3000
 order=lm;best=lm[0][0]
 for d in range(1,30):
  try:
   scored=[];a=-INF
   for s,m in order:
    v=-srch(m[1],sd^1,d-1,-INF,-a,0 if isc else nc+1,1)
    scored+=(v,s,m),
    if v>a:a=v
   scored.sort(reverse=True)
   order=[(s,m) for _,s,m in scored];best=order[0][0]
  except TO:break
 return best
def post(p,b):return json.load(U.urlopen(U.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:mv=pick(g["position"],g["legal_moves"])
  except Exception:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
