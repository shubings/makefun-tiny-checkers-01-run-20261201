import json,os,urllib.request as U
E=os.getenv("MAKEFUN_ENV_URL")
SQ=[];ST=[];JP=[];NB=[];FB=[];FW=[];PM=[];PK=[];DR=((0,1),(2,3),(0,1,2,3))
def IX(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 else-1
for i in range(32):
 r,k=i//4,i%4;f=2*k+(r&1);SQ+=chr(97+f)+str(r+1),;st=[];jp=[];nb=fb=fw=0
 for d,dr,df in ((0,1,-1),(1,1,1),(2,-1,-1),(3,-1,1)):
  s=IX(r+dr,f+df);s2=IX(r+2*dr,f+2*df);st+=s,;jp+=(s,s2) if s>=0 and s2>=0 else None,
  if s>=0:
   nb|=1<<s
   if d<2:fb|=1<<s
   else:fw|=1<<s
 ST+=st,;JP+=jp,;NB+=nb,;FB+=fb,;FW+=fw,
 c=6-abs(2*f-7);PM+=100+(0,3,7,13,21,32,46,0)[r]+2*c+6*(r==0),;PK+=170+3*c+4*(1<r<6),
PMW=PM[::-1];PKW=PK[::-1]
def ev(st):
 bm,bk,wm,wk=st;o2=bm|bk|wm|wk;e=~o2;s=md=0
 for m,tab,nb,sg,v in ((bm,PM,FB,1,100),(bk,PK,NB,1,170),(wm,PMW,FW,-1,100),(wk,PKW,NB,-1,170)):
  while m:b=m&-m;i=b.bit_length()-1;s+=sg*(tab[i]+3*(e&nb[i]).bit_count());md+=sg*v;m^=b
 return s+md*(24-o2.bit_count())//32
def gen(st,sd):
 o=2*sd;occ=st[0]|st[1]|st[2]|st[3];op=st[2-o]|st[3-o]
 far=7-7*sd;caps=[];steps=[]
 def cap(st,i,path,king,occ,op,ds):
  moved=0
  for d in ds:
   j=JP[i][d]
   if j and (op>>j[0])&1 and not (occ>>j[1])&1:
    moved=1;ns=st[:];ns[3-o-(ns[2-o]>>j[0]&1)]^=1<<j[0]
    ns[o+king]^=(1<<i)|(1<<j[1])
    if not king and j[1]//4==far:
     ns[o]^=1<<j[1];ns[o+1]|=1<<j[1];caps.append((path+(j[1],),ns))
    else:cap(ns,j[1],path+(j[1],),king,occ^(1<<i)^(1<<j[0])|(1<<j[1]),op^(1<<j[0]),ds)
  if not moved and len(path)>1:caps.append((path,st))
 for king in 0,1:
  ds=DR[2 if king else sd];m=st[o+king]
  while m:
   b=m&-m;i=b.bit_length()-1;m^=b;cp=0
   for d in ds:
    j=JP[i][d]
    if not cp and j and (op>>j[0])&1 and not (occ>>j[1])&1:
     cap(st,i,(i,),king,occ,op,ds);cp=1
    s=ST[i][d]
    if s>=0 and not (occ>>s)&1:
     ns=st[:];ns[o+king]^=1<<i;ns[o+king+(not king and s//4==far)]|=1<<s;steps+=((i,s),ns),
 return (caps,1) if caps else (steps,0)
INF=10**9;TT={};ND=[0];CP=[0]
class TO(Exception):pass
def srch(st,sd,d,a,b,nc,ply,TG=TT.get,ND=ND,CP=CP):
 if nc>=40:return 0
 ND[0]+=1
 if ND[0]>CP[0]:raise TO
 key=(*st,sd,nc*(nc>20))
 ent=TG(key);tm=ent and ent[3]
 if ent and ent[0]>=d:
  _,val,fl,_=ent
  a=max(a,val) if fl==1 else a;b=min(b,val) if fl==2 else b
  if fl==0 or a>=b:return val
 moves,isc=gen(st,sd)
 if not moves:return -100000+ply
 if d<=0 and not isc:return ev(st)*(1-2*sd)
 nc2=0 if isc else nc+1
 if d>2 and not isc and ply and st[2*sd]:
  v=-srch(st,sd^1,d-3,-b,-b+1,nc2,ply+1)
  if v>=b:return v
 oo=2-2*sd;om=st[oo].bit_count();ok=st[oo+1].bit_count()
 def sc(m):return 10**7*(tm==m[0])+(1000*len(m[0])+100*(om-m[1][oo].bit_count())+170*(ok-m[1][oo+1].bit_count()) if isc else 500*(m[0][1]//4==7-7*sd))
 moves.sort(key=sc,reverse=1)
 best=-INF;a0=a
 for ix,m in enumerate(moves):
  if ix==0:v=-srch(m[1],sd^1,d-1,-b,-a,nc2,ply+1)
  else:
   rd=d-1-(ix>2 and d>2 and not isc)
   v=-srch(m[1],sd^1,rd,-a-1,-a,nc2,ply+1)
   if a<v<b:v=-srch(m[1],sd^1,d-1,-b,-a,nc2,ply+1)
  if v>best:best,bmv=v,m[0]
  if v>a:a=v
  if a>=b:break
 TT[key]=(d,best,2 if best<=a0 else (1 if best>=b else 0),bmv)
 return best
def pick(pos,legal):
 p=pos.split();sd=p[1]=="w";nc=int(p[2]);st=[0]*4
 for i,c in enumerate(p[0]):
  if c in "bBwW":st["bBwW".index(c)]|=1<<i
 moves,isc=gen(st,sd)
 lm=[(s,m) for m in moves if(s:="".join(SQ[x] for x in m[0]))in legal]
 if len(lm)<2:return lm[0][0] if lm else legal[0]
 TT.clear();ND[0]=0
 CP[0]=4500+max(0,14-sum(map(int.bit_count,st)))*1500
 order=lm;best=lm[0][0]
 for d in range(1,30):
  try:
   scored=[];a=-INF
   for s,m in order:
    v=-srch(m[1],sd^1,d-1,-INF,-a,0 if isc else nc+1,1)
    scored+=(v,s,m),
    if v>a:a=v
   scored.sort(reverse=1)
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
