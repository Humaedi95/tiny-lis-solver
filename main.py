from bisect import*
import os
f=os.listdir('/input')[0]
a=iter(map(int,open('/input/'+f).read().split()))
o=[]
for _ in range(next(a)):
 d=[]
 for x in [next(a) for _ in range(next(a))]:
  j=bisect_left(d,x);d[j:j+1]=[x]
 o+=len(d),
open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,o)))
