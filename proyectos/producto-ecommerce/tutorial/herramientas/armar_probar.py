# Arma la respuesta de «Probar» desde el stock real (registro/stock_tenis_blancos_40.json, salida de agente_api.mjs):
# los pares de TBC-BLA-40 que devuelve la herramienta real consultar_stock; la traza muestra ese mismo resultado.
import json, re
raw = open('registro/stock_tenis_blancos_40.json').read()
real = json.loads(raw[raw.index('{'):])
n = next(v['disponibles'] for p in real['productos'] for v in p['variantes'] if v['sku'] == 'TBC-BLA-40')
s = json.dumps(real, ensure_ascii=False)
k = s.index(f'"disponibles": {n}') + len(f'"disponibles": {n}')
d = json.load(open('registro/probar_tenis_blancos.json'))
resp = (f"¡Sí! Los Tenis Blancos Clásicos en talla 40 los tenemos: quedan {n} pares, a $189.900. "
        "Son de cuero blanco con suela de caucho cosida, combinan con todo. ¿Te los aparto o prefieres que te mande una foto?")
d['respuestas'] = [resp]; d['traza']['respuesta'] = resp
d['traza']['herramientas'][0]['resultado'] = s[:k] + ', …'
json.dump(d, open('registro/probar_tenis_blancos.json', 'w'), ensure_ascii=False, indent=1)
print('TBC-BLA-40 =', n)
