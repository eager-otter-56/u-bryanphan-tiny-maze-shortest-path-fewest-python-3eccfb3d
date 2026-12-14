import os
E=os.getenv;i=E('MAKEFUN_INPUT_DIR','/input');o=E('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(i)[0];t=open(i+'/'+f).read().split();r=''
for _ in[0]*int(t.pop(0)):
 R=int(t.pop(0));t.pop(0);w=len(t[0])+1;g='#'*w+'#'.join(t[:R])+'#'*w;t=t[R:];s,e=map(g.find,'SE');q=v={s};d=0
 while q and e not in q:
  q={y for x in q for y in(x-1,x+1,x-w,x+w)if g[y]!='#'}-v;v|=q;d+=1
 r+=f"{(e in q)*d or-1}\n"
open(o+'/'+f[:-2]+'out','w').write(r)
