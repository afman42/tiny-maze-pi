import os,glob
I=os.environ.get("MAKEFUN_INPUT_DIR","/input");O=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(O,exist_ok=True)
for f in glob.glob(I+"/*.in"):
 t=iter(open(f).read().split());n=int(next(t));r=[]
 for _ in range(n):
  R=int(next(t));C=int(next(t));W=C+1;g="#"*W
  for _ in range(R):g+=next(t)+"#"
  g+="#"*(W-len(g)%W)
  e=g.index("E");s=g.find("S");a={s};v={s};d=0
  while v and e not in v:
   v={j for i in v for j in(i-1,i+W,i-W,i+1)if g[j]!="#"and j not in a};a|=v;d+=1
  r+=[str(d if e in v else -1)]
 open(O+"/"+f[f.rfind("/")+1:-3]+".out","w").write("\n".join(r)+"\n")
