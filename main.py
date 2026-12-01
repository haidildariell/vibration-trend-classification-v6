import json,os
M=lambda a:sorted(a)[len(a)//2]
e=os.environ
f=os.listdir(e.get("MAKEFUN_INPUT_DIR","/input"))[0];t,v=json.load(open(e.get("MAKEFUN_INPUT_DIR","/input")+"/"+f)).values()
s=sorted(v);g=max(range(len(s)-1),key=lambda i:s[i+1]/s[i])
if s[g]*4<s[-1]:t,v=zip(*[x for x in zip(t,v)if x[1]>s[g]])
n=len(v);L="no_change";on=None;y=None;D="insufficient_data"
if n<15 or t[-1]-t[0]<14:L=D
else:
 w=n//5;a,q,z=[M(v[i*w:(i+1)*w])for i in(0,3,4)]
 p=max(M(v[i:i+8])for i in range(n-8))
 st=w
 if p>a*1.5 and z<a+(p-a)*.55:L="spike_recovery";y=(a+p)/2;st=0
 elif z>a*1.15:
  if z>q*1.18:L="sustained_rise";y=a+(z-a)/16
  else:L="step_stable";y=a+(z-a)/4
 if y is not None:
  for i in range(st,n-5):
   if M(v[i:i+3])>y and M(v[i+4:i+7])>y:on=t[i];break
 elif L=="no_change":
  b=M(v[:-5]);jj=0
  while jj<n and v[-1-jj]>b*1.25:jj+=1
  if 2<=jj<=5 and 2*t[-1]-t[-1-jj]-t[-2-jj]<14:L=D
open(e.get("MAKEFUN_OUTPUT_DIR","/output")+"/"+f[:-2]+"out","w").write(json.dumps({"label":L,"onset_time":on}))
