# main.py — news-27 b76 long-tail rebuild (stdlib only: copies the pre-rendered entry.png to the output dir).
import os, shutil
HERE=os.path.dirname(os.path.abspath(__file__))
SRC=os.path.join(HERE,"entry.png")
if not os.path.isfile(SRC): raise SystemExit("entry.png missing next to main.py")
OUT=os.environ.get("MAKEFUN_OUTPUT_DIR","out")
os.makedirs(OUT,exist_ok=True)
DST=os.path.join(OUT,"entry.png")
shutil.copyfile(SRC,DST)
assert os.path.getsize(DST)==os.path.getsize(SRC), "copy size mismatch"
print("wrote",DST,os.path.getsize(DST),"bytes")
