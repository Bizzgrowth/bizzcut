import sys, cv2, numpy as np
sys.argv, files = sys.argv[:1], sys.argv[1:]
sys.path.insert(0, "/home/dikay/Documentos/bizzcut/proyectos/editar-con-claude/v4"); from ojos import medir
for f in files:
    im = cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2RGB)
    if "tel_" in f:   # sprite 6x5 de 270x480
        h, w = 480, 270; vals = []
        for r in range(im.shape[0] // h):
            for c in range(6):
                t = im[r*h:(r+1)*h, c*w:(c+1)*w]
                if t.mean() < 3: continue
                m = medir(cv2.resize(t, (540, 960))); vals.append(m["blink"] if m else None)
        print(f, "max", max(v for v in vals if v is not None), "sin cara", sum(v is None for v in vals), [v for v in vals])
    else:
        m = medir(cv2.resize(im, (im.shape[1]*2, im.shape[0]*2))); print(f, m)
