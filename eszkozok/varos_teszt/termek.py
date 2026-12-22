import json,sys,subprocess
ids=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else ['konyvtar','pekseg','bank','muzeum','var','labor','eromu','kikoto']
extra=sys.argv[3] if len(sys.argv)>3 else ''
l=[[i,"return await BE('%s',60);"%i + extra,"vaszon"] for i in ids]
print(subprocess.run(['timeout','570','python3','kep.py',json.dumps(l),sys.argv[2] if len(sys.argv)>2 else 'varos-uj?c=HU&g=4'],capture_output=True,text=True).stdout[:3000])
