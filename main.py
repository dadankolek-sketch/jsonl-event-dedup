import json as J,os;S=os.environ;s=S["MAKEFUN_INPUT_DIR"];n=os.listdir(s)[0];b={}
for L in open(s+"/"+n,"rb"):
 try:
  r=J.loads(L,parse_constant=int);i=r["id"];t=r["ts"]
  if i>""and type(t)is int and t>b.get(i,[t-1])[0]:b[i]=t,i,r
 except:0
open(S["MAKEFUN_OUTPUT_DIR"]+"/"+n[:-2]+"out","w").writelines(J.dumps(v[2],separators=",:")+"\n"for v in sorted(b.values()))