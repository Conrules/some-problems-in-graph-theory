"""Check the cyclic interval coloring certificates only."""
import subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parent
for line in (
 "OC_counterexample_check.py",
 "OC3_verify.py OC2_t5_D5.json",
 "OC7_verify_product.py OC2_t5_D5.json OC6_D6_t67.json",
):
    print("Checking",line,flush=True)
    subprocess.run([sys.executable,"-I","-B",*line.split()],cwd=root,check=True)
