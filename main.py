import os
i,o=[os.getenv('MAKEFUN_'+k+'_DIR','/'+k.lower())for k in('INPUT','OUTPUT')]
f=os.listdir(i)[0]
a=open(i+'/'+f).read().split()
w=open(o+'/'+f[:~1]+'out','w')
p=1
for _ in[0]*int(a[0]):
 r,c=map(int,a[p:p+2]);p+=2;b=c+1;g='#'*b+'#'.join(a[p:p+r])+'#'*b;p+=r
 s,e=map(g.find,'SE');d={s:0};q=[s]
 for x in q:
  for y in x-1,x+1,x-b,x+b:
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=[y]
 print(d.get(e,-1),file=w)
