import os
from bisect import*
g=os.getenv
i=g('MAKEFUN_INPUT_DIR','/input')
f,=os.listdir(i)
w=open(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write
for i in[*open(i+'/'+f)][2::2]:
 d=[]
 for x in map(int,i.split()):d[(j:=bisect_left(d,x)):j+1]=x,
 w(f'{len(d)}\n')