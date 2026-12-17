import os
E=os.environ.get;I=E("MAKEFUN_INPUT_DIR","/input");O=E("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(O,511,1)
for f in os.listdir(I):
 if".in"==f[-3:]:
  t=iter(open(I+"/"+f).read().split());n=int(next(t));r=""
  for _ in"0"*n:
   R=int(next(t));C=int(next(t));W=C+1;g="#"*W
   for _ in"0"*R:g+=next(t)+"#"
   g+="#"*W
   e=g.index("E");s=g.find("S");a=v={s};d=0
   while v and e not in v:v={j for i in v for j in(i-1,i+W,i-W,i+1)if g[j]>"#"and j not in a};a|=v;d+=1
   r+=f"{d if e in v else -1}\n"
  open(O+"/"+f[:-3]+".out","w").write(r)
