import sys,json;sys.path.insert(0,'/tmp')
from sizes import S
from folds import F
G=[("bent","Folding devices, half open",.44),("fold","Folding devices, open and closed",.36),("phone","Phones",.44),("tab","Tablets",.3),("lap","Laptops",.3),("big","Big screens",.19)]
def g(i):
    if i.startswith(('duo','flip','zfold','ultra-in','tri')) or i=='laptop-fold-open':return 'fold'
    if i.startswith('ipad'):return 'tab'
    if i in('laptop-small','laptop-hd','macbook-air','laptop-15','macbook-16','half'):return 'lap'
    if i in('desktop','desktop-2k','ultrawide','tall','tv','fourk'):return 'big'
    return 'phone'
D=[dict(id=i,n=n,w=w,h=h,f=f,g='bent') for i,n,w,h,f in F]+[dict(id=i,n=n,w=w,h=h,g=g(i)) for i,n,w,h,k in S]
html=open('/tmp/screens.html').read().replace('/*DATA*/','const G='+json.dumps(G)+',D='+json.dumps(D)+';')
open('/home/claude/screens/index.html','w').write(html)
