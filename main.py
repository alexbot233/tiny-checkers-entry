import json,os,sys,urllib.request as U
E=os.environ.get('MAKEFUN_ENV_URL')or sys.exit(1)
F='abcdefgh'
P=json.dumps;L=json.loads
def R(p,b):
 r=U.Request(E+p,P(b).encode(),{'content-type':'application/json'})
 try:
  with U.urlopen(r)as x:return L(x.read())
 except Exception as e:
  try:return L(e.read())
  except:return {}
def I(s):return(int(s[1])-1)*4+F.index(s[0])//2
def S(i):r=i//4;return F[(i%4)*2+r%2]+str(r+1)
D=(( -1,-1),(-1,1),(1,-1),(1,1))
def mj(b,i,c,k,p,cd,o):
 r=i//4;f=(i%4)*2+r%2;fd=0
 ds=D if k else(((1,-1),(1,1))if c=='b'else((-1,-1),(-1,1)))
 for dr,df in ds:
  r1=r+dr;f1=f+df;r2=r+dr*2;f2=f+df*2
  if 0<=r2<8 and 0<=f2<8:
   j=r1*4+f1//2;l=r2*4+f2//2;t=b[j]
   if t!='.'and t.lower()!=c and b[l]=='.'and j not in cd:
    fd=1;nb=b[:];nb[l]=nb[i];nb[i]='.';nb[j]='.';np=p+S(l)
    if not k and((c=='b'and r2==7)or(c=='w'and r2==0)):nb[l]=c.upper();o.append(np)
    else:
     if not mj(nb,l,c,k or nb[l]in'BW',np,cd|{j},o):o.append(np)
 return fd
def mv(b,c):
 o=[];cap=0
 for i,p in enumerate(b):
  if p!='.'and p.lower()==c:
   if mj(b,i,c,p in'BW',S(i),set(),o):cap=1
 if cap:return o,1
 for i,p in enumerate(b):
  if p!='.'and p.lower()==c:
   r=i//4;f=(i%4)*2+r%2;k=p in'BW';ds=D if k else(((1,-1),(1,1))if c=='b'else((-1,-1),(-1,1)))
   for dr,df in ds:
    r2=r+dr;f2=f+df
    if 0<=r2<8 and 0<=f2<8:
     j=r2*4+f2//2
     if b[j]=='.':o.append(S(i)+S(j))
 return o,0
def ap(b,m,c):
 nb=b[:];n=len(m);i=I(m[:2]);p=nb[i];nb[i]='.';x=2
 while x<n:
  j=I(m[x:x+2]);r1=i//4;f1=(i%4)*2+r1%2;r2=j//4;f2=(j%4)*2+r2%2
  if abs(r2-r1)==2:nb[((r1+r2)//2)*4+((f1+f2)//2)//2]='.'
  nb[j]=p
  if p=='b'and r2==7:p='B';nb[j]=p
  if p=='w'and r2==0:p='W';nb[j]=p
  i=j;x+=2
 return nb
W=(0,4,0,4,1,0,2,0,0,2,0,3,2,0,3,0,0,3,0,4,4,0,4,0,0,4,0,4,0,0,0,0)
def ev(b,c):
 s=bm=bk=wm=wk=0
 for i,p in enumerate(b):
  if p=='.':continue
  r=i//4;k=p in'BW'
  if k:v=180
  else:a=r if p=='b'else 7-r;v=100+a*3+((p=='b'and r==0)or(p=='w'and r==7))*6
  v+=W[i]
  if p.lower()=='b':bm+=1;bk+=k;s+=v
  else:wm+=1;wk+=k;s-=v
 t=bm+wm;md=bm+bk-wm-wk;s+=(24-t)*md*3
 return (s if c=='b'else -s)+3
N=0;X=7000
def ab(b,c,d,a,be):
 global N;N+=1
 if N>X:return 0,1
 ms,cap=mv(b,c)
 if not ms:return -30000+d,0
 if d<=0:
  if cap:return ab(b,c,1,a,be)
  return ev(b,c),0
 oc='w'if c=='b'else'b';best=-40000
 ms.sort(key=lambda m:(-(len(m)>2),-len(m),-(1 if(b[I(m[:2])]=='b'and m[-1]=='8')or(b[I(m[:2])]=='w'and m[-1]=='1')else 0)))
 for m in ms:
  nb=ap(b,m,c);v,cut=ab(nb,oc,d-1,-be,-a)
  if cut:return 0,1
  v=-v
  if v>best:best=v
  if best>a:a=best
  if a>=be:break
 return best,0
def pk(pos,lm,nc):
 global N
 if len(lm)<2:return lm[0]
 b=list(pos.split()[0]);c=pos.split()[1];best=lm[0];oc='w'if c=='b'else'b'
 dp=0
 if nc>28:
  e=ev(b,c);dp=1 if e>60 else 0
 for d in range(1,30):
  N=0;cur=best;cv=-50000;a=-50000;be=50000;ok=1
  oms=sorted(lm,key=lambda m:(-(len(m)>2),-len(m),-(1 if(b[I(m[:2])]=='b'and m[-1]=='8')or(b[I(m[:2])]=='w'and m[-1]=='1')else 0)))
  for m in oms:
   nb=ap(b,m,c);v,cut=ab(nb,oc,d-1,-be,-a)
   if cut:ok=0;break
   v=-v
   if dp and len(m)>2:v+=20
   if v>cv:cv=v;cur=m
   if v>a:a=v
  if ok:
   best=cur
   if cv>20000 or N>=X:break
  else:break
 return best
def main():
 while 1:
  g=R('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   pos=g['position'];lm=g['legal_moves'];nc=int(pos.rsplit(' ',1)[1])
   m=pk(pos,lm,nc)
   r=R('/move',{'game':g['game'],'move':m})
   if 'error'in r:r=R('/move',{'game':g['game'],'move':lm[0]})
   g=r
if __name__=='__main__':main()
