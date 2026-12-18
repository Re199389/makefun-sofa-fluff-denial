import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

here = os.path.dirname(os.path.abspath(__file__))
source = os.path.join(here, "entry.png")
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
target = os.path.join(output_dir, "entry.png")
shutil.copyfile(source, target)
print(f"wrote {target} ({os.path.getsize(target)} bytes)")
