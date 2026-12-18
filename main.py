import os, base64
here=os.path.dirname(os.path.abspath(__file__))
data=open(os.path.join(here,"entry_png_b64.txt")).read()
os.makedirs("/output",exist_ok=True)
open("/output/entry.png","wb").write(base64.b64decode(data))
