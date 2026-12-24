from pathlib import Path
import subprocess,tempfile,re
EXPECTED=[1,2,3,6,11,23,47,106,235,551,1301,3159,7741,19320,48629,123867,317955,823065,2144505,5623756]
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'tree'
    subprocess.run(['g++','-O3','-std=c++17',str(root/'search.cpp'),'-o',str(exe)],check=True)
    for n,total in enumerate(EXPECTED,3):
        p=subprocess.run([str(exe),'0',str(n),'29015'],capture_output=True,text=True,check=True)
        m=re.fullmatch(r'COMPLETE (\d+) no6 (\d+) no5 (\d+) no4 (\d+) calls (\d+) nodes (\d+)\s*',p.stdout)
        assert m and int(m[1])==total,(n,p.stdout)
        print('n='+str(n),p.stdout.strip(),flush=True)
print('PASS: all unlabeled trees of orders 3..22, using exact leaf-capacity Hall test.')
