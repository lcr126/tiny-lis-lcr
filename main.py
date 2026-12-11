import os,bisect as b
i=os.listdir('/input')[0]
w=open(f'/output/{i[:-3]}.out','w')
for _ in[0]*next(a:=map(int,open('/input/'+i).read().split())):
 d=[]
 for _ in[0]*next(a):j=b.bisect_left(d,x:=next(a));d[j:j+1]=x,
 print(len(d),file=w)
