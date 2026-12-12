import sys, time
from plantilla import *
import guiones_pa as GP
for g in GP.GUIONES:
    if os.path.exists(f"/home/claude/video/salida/{g['archivo']}"):
        continue
    t=time.time()
    s,d=hacer_video(g)
    print(g["codigo"], round(d,1), "s de video en", round(time.time()-t), "s", flush=True)
print("FIN", flush=True)
