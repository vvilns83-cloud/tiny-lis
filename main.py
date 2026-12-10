import os
from bisect import bisect_left as B
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f).read().split());o=[]
for _ in range(next(d)):
 t=[]
 for x in[next(d)for _ in range(next(d))]:
  i=B(t,x);t[i:i+1]=[x]
 o+=str(len(t)),
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o))
