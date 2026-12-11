import os
from bisect import*
i=os.listdir('/input')[0];d=map(int,open('/input/'+i).read().split());o=''
for _ in range(next(d)):
 a=[]
 for _ in range(next(d)):j=bisect_left(a,x:=next(d));a[j:j+1]=x,
 o+=f'{len(a)}\n'
open('/output/'+i[:-2]+'out','w').write(o)
