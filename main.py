import os
from bisect import*
try:f='/input/'+os.listdir('/input')[0]
except:f=0
a=[*map(int,open(f,'rb').read().split())];o='';i=1
while i<len(a):
 n=a[i];i+=1;t=[]
 for x in a[i:i+n]:
  j=bisect_left(t,x)
  try:t[j]=x
  except:t+=x,
 i+=n;o+=f'{len(t)}\n'
r=o
try:os.makedirs('/output',exist_ok=1);open('/output/'+f[7:-3]+'.out','w').write(r)
except:print(r)
