import os,hashlib,json,requests,sys
root='/home/user/-/mka-alpha';T='team_iWLViMrOdIcPPvXGaK9kgyR5';A='https://api.vercel.com'
H={'Authorization':'Bearer proxy-injected'}
files=[]
for d,_,fs in os.walk(root):
  for f in fs:
    p=os.path.join(d,f);b=open(p,'rb').read();h=hashlib.sha1(b).hexdigest()
    r=requests.post(A+'/v2/files?teamId='+T,headers={**H,'x-vercel-digest':h,'Content-Type':'application/octet-stream'},data=b)
    if r.status_code not in(200,201):print(p,r.status_code,r.text[:200])
    files.append({'file':os.path.relpath(p,root),'sha':h,'size':len(b)})
print(len(files),'files')
body={'name':'it-step-alpha','files':files,'target':'production','projectSettings':{'framework':None,'buildCommand':None,'outputDirectory':None,'installCommand':None}}
r=requests.post(A+'/v13/deployments?teamId='+T+'&skipAutoDetectionConfirmation=1',headers=H,json=body)
j=r.json();print(r.status_code,j.get('url'),j.get('readyState'),j.get('alias'),j.get('error'))
