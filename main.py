from glob import*
f=glob('/input/*')[0]
a=open(f).read().split()[1:];o=''
while a:
 r=int(a.pop(0));c=int(a.pop(0))+1
 g='#'*c+'#'.join(a[:r])+'#'*c;a=a[r:]
 q={g.find('S')};v=q;e=g.find('E');d=0
 while q and e not in q:q={i+x for i in q for x in(1,-1,c,-c)if g[i+x]!='#'}-v;v|=q;d+=1
 o+=f'{d*(e in q)or-1}\n'
open('/output/'+f[7:-2]+'out','w').write(o)
