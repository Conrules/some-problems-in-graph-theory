"""Run with Python 3.10+ and NumPy. No network or solver required."""
from pathlib import Path
import os
import subprocess
import sys

BASE = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit("Use Python without -O.")
for sub, name in [
    ("kempe1997","check"),
    ("youngs1991_cover","verify"),
    ("partitionable2000","check_min"),
    ("partitionable2000","verify"),
    ("broadcast2000","verify"),
    ("jiang_kim_west2003","verify"),
    ("gropp1999_pg23","verify"),
    ("rowlinson1999_witt","verify"),
    ("martin1997_soicher","geom"),
    ("martin1997_soicher","verify"),
]:
    print(f"\n[{sub}/{name}.py]",flush=True)
    subprocess.run([sys.executable, "-B", "-X", "utf8", f"{name}.py"], check=True,
                   cwd=BASE/sub, env=dict(os.environ, OPENBLAS_NUM_THREADS="1", PYTHONOPTIMIZE=""))

print("\n[grid]")
for m in range(1,51):
    for n in range(1,51):
        if m+n == 2:
            continue
        v,h,e=(m+1)*(n+1),(m+1)*n,m*(n+1)
        N=v+h+e+m*n+1
        V=lambda i,j:(m+1)*j+i+1
        H=lambda i,j:v+(m-i)*n+n-j
        E=lambda i,j:v+h+i*(n+1)+n+1-j
        F=lambda i,j:v+h+e+m*j+m-i
        labels=[N]
        for f,rows,cols in [(V,m+1,n+1),(H,m+1,n),(E,m,n+1),(F,m,n)]:
            labels.extend(f(i,j) for i in range(rows) for j in range(cols))
        assert sorted(labels)==list(range(1,N+1))
        def weight(i,j):
            return (V(i,j)+V(i+1,j)+V(i,j+1)+V(i+1,j+1)
                    +H(i,j)+H(i+1,j)+E(i,j)+E(i,j+1)+F(i,j))
        w=weight(0,0)
        assert all(weight(i,j)==w+5*(i+m*j) for i in range(m) for j in range(n))
print("PASS: 2499 grids and all preceding checks.")

