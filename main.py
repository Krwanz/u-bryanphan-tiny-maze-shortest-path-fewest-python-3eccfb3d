import os;e=os.getenv;i=e('MAKEFUN_INPUT_DIR')or'/input';o=e('MAKEFUN_OUTPUT_DIR')or'/output';f=os.listdir(i)[0];L=iter(open(i+'/'+f).read().split());a=[]
for _ in range(int(next(L))):
 r=int(next(L));w=int(next(L))+1;g='#'*w+'#'.join(next(L)for _ in range(r))+'#'*w;s=g.find('S');t=g.find('E')
 q=[s];d={s:0}
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if'#'!=g[y]and y not in d:d[y]=d[x]+1;q+=y,
 a+=str(d.get(t,-1)),
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(a))
