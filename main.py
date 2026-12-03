import json,os
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
def W(s):
 r=[];t=''
 for c in s+' ':
  if c.isalnum():t+=c
  elif t:r+=[t];t=''
 return r
def N(s):return[w for w in W(s)if w[0].isupper()and w!='I']
G=os.environ.get;I=G('MAKEFUN_INPUT_DIR','/input');O=G('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(O,exist_ok=True)
for f in os.listdir(I):
 if f[-3:]=='.in':
  d=json.load(open(I+'/'+f,'rb'));g=d['message'];m={w.lower()for w in W(g)if len(w)>2}
  u=[h[6:]for h in d['history']if h[:6]=='user: '];c=[h[11:]for h in d['history']if h[:11]=='companion: ']
  r=[]
  for l in u:
   if any(len(w)>2 and w.lower()in m for w in W(l)):r+=[n for n in N(l)if n not in r]
  e=[];a=N(g)
  if a:
   s=''
   for n in a:
    if s and len(s)+1+len(n)>100:e+=[s];s=''
    s+=(s and ' ')+n
   e+=[s]
  p=d['name']+' '+M[d['mood']]+(' '+' '.join(r)if r else'')
  if c and[w.lower()for w in W(p)]==[w.lower()for w in W(c[-1])]:p+=' again'
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':e})+'\n')
