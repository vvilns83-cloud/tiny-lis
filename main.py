from bisect import*
from glob import*
f=glob('/input/*')[0];a=[*map(int,open(f).read().split())];i=1;o=[]
for _ in[0]*a[0]:
 n=a[i];i+=1;p=[]
 for x in a[i:i+n]:j=bisect_left(p,x);p[j:j+1]=[x]
 i+=n;o+=len(p),
open('/output/'+f[7:-3]+'.out','w').write('\n'.join(map(str,o)))
