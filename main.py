import os
g=os.getenv;i=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output');x,=os.listdir(i);t=iter(open(i+'/'+x).read().split());n=lambda:int(next(t));w=open(o+'/'+x[:-2]+'out','w').write
for _ in' '*n():
 r,W=n(),n()+1;g='#'*W+'#'.join(next(t)for _ in' '*r)+'#'*W;e=g.index('E');f=v={g.index('S')};r=0
 while f and e not in f:f={q for p in f for d in(1,-1,W,-W)if g[q:=p+d]!='#'}-v;v|=f;r+=1
 w(f'{r*(e in f)or-1}\n')