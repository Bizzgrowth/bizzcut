# Uso: python3 beats/ver.py A B  → palabras de Dayanne entre A y B (segundos del montaje), con tiempo relativo a A.
import json,sys,os
L=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'linea.json')))
a,b=float(sys.argv[1]),float(sys.argv[2])
line=[];t0=None
for s,e,w,k in L:
    if a-0.05<=s<b:
        if t0 is None or s-t0>3.0 or len(line)>10:
            if line: print(' '.join(line))
            line=[f'[{s-a:6.2f}]']; t0=s
        line.append(w)
print(' '.join(line))
