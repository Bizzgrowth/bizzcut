# 04 · Seguimiento. Pipeline real «Remodelación»: Gabriela López ya está en «Presupuesto enviado» (la movió el CRM al
# aprobar el P-0133) y las 3 reglas de esa etapa: aviso al dueño, seguimiento a los 2 días y segundo seguimiento a los 5.
from base import *  # noqa: F403
PAG = (capa("c1", "c/pipeline_gabriela", extra=hl3("h1", 1057, 630, 266, 122, 10))
       + capa("c2", "c/reglas_abajo", oculto=True, extra=hl3("h2", 380, 418, 778, 132, 10) + hl3("h3", 380, 563, 778, 118, 10)))
pantalla_escena("04_seguimiento", PAG)
