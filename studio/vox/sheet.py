import sys,importlib,time
from PIL import Image
M=importlib.import_module(sys.argv[1]);ts=[float(x) for x in sys.argv[3:]];w,h=540,960;n=min(4,len(ts));S=Image.new('RGB',(w*n,h*((len(ts)+n-1)//n)))
for i,t in enumerate(ts):
    a=time.time();S.paste(Image.fromarray(M.render(t)).resize((w,h)),((i%n)*w,(i//n)*h));print(t,round(time.time()-a,2),end=' | ')
S.save(sys.argv[2],quality=85)
