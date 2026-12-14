# Arma scripts/datos-rivera.mjs (catálogo, inventario, clientes y pedidos) y scripts/ia-rivera.mjs (la IA) a partir
# del script de Nativa Moda del repo: mismas llamadas a la API, datos de Calzado Rivera.
import re, os
M = "marca/scripts/"
src = open(M + "datos-nativa.mjs", encoding="utf-8").read()
cat_js = open("registro/registro_catalogo.js", encoding="utf-8").read()

def entre(s, a, b):
    i = s.index(a); j = s.index(b, i); return s[i:j]

cabecera_nativa = src[: src.index("import { existsSync")]
CAB = """#!/usr/bin/env node
// Catálogo e inventario de CALZADO RIVERA (tienda de zapatos de Bucaramanga que vende por WhatsApp e Instagram).
//
// Sale de datos-rivera/catalogo-calzado-rivera.xlsx (la hoja que entregó la tienda): cada referencia con su precio y sus
// pares por talla (35 a 42) y color; SKU y stock mínimo en inventario, dos bodegas, la foto de cada referencia para que
// la IA la mande, clientes, pedidos con su envío y una campaña de recompra en borrador.
// Usa SOLO la API (login y token Bearer). No manda mensajes ni envía ni aprueba campañas.
// La IA (tono, cambios, envíos por ciudad y guía de tallas) va aparte: scripts/ia-rivera.mjs.
//
// Uso (desde la carpeta del repo, donde está el .env):
//   node scripts/datos-rivera.mjs [URL]
//
// Variables (o argumento posicional para la URL):
//   CRM_URL         por defecto http://localhost:<API_PUERTO del .env, o 4400>
//   CRM_EMAIL       por defecto SEED_OWNER_EMAIL del .env, o owner@crm.local
//   CRM_CUENTA_ID   el negocio donde cargar (si el usuario es de plataforma); por defecto el primero activo
//   CRM_CONTRASENA  si falta se lee SEED_OWNER_PASSWORD del .env (no se imprime)
//   RIVERA_FOTOS    carpeta de las fotos (por defecto datos-rivera/fotos)
//
// Es seguro repetirlo: cada parte busca lo que ya existe (por código, SKU, nombre o teléfono) y solo crea lo que falta.
// Todos los teléfonos son inventados (+57 300 000 0xxx) y los correos, @ejemplo.test.

"""
s = CAB + src[src.index("import { existsSync"):]
s = s.replace("const CARPETA_FOTOS = process.env.NATIVA_FOTOS ?? join('datos-nativa', 'fotos');",
              "const CARPETA_FOTOS = process.env.RIVERA_FOTOS ?? join('datos-rivera', 'fotos');")

# --- catálogo
viejo_cat = entre(s, "const T_SUP = ", "//*********************************************************//\n//****  Conocimiento")
nuevo_cat = """const TALLAS = ['35', '36', '37', '38', '39', '40', '41', '42'];

// Pares por talla (35 a 42), tal como vienen en la hoja. Las tallas en 0 quedan agotadas; las que tienen 1 par quedan
// bajo el mínimo (alerta visible en Calzado e inventario › Estado).
// [prefijoSku, nombre, categoría, precio COP, guía, tallas, descripción, sinónimos, foto, color de la foto, colores {color: [pares…]}]
const CATALOGO = [
""" + cat_js + """];

// Lo que queda en la tienda de Cabecera (el resto, en la Bodega Bucaramanga). [sku, pares]
const EN_SHOWROOM = { 'TBC-BLA-38': 2, 'TBC-BLA-40': 1, 'MOC-MIE-39': 1, 'BCH-MIE-40': 1, 'STC-NUD-37': 1 };
const STOCK_MINIMO = 2;

const codigoColor = (color) => {
  const p = sinTildes(color).toUpperCase().split(/\\s+/);
  return p.length === 1 ? p[0].slice(0, 3) : p[0].slice(0, 3) + p[1][0];
};
const skuDe = (prefijo, color, talla) => `${prefijo}-${codigoColor(color)}-${sinTildes(talla).toUpperCase()}`;

"""
s = s.replace(viejo_cat, nuevo_cat)

# --- quita el bloque de definiciones de la IA (va en ia-rivera.mjs)
ia_defs = entre(s, "//*********************************************************//\n//****  Conocimiento", "//*********************************************************//\n//****  Personas")
s = s.replace(ia_defs, "")

# --- personas, pipeline y pedidos
viejo_pers = entre(s, "// [nombres, primerApellido, segundoApellido, teléfono, ciudad, dirección, canal]", "//*********************************************************//\n//****  Ejecución")
nuevo_pers = """// [nombres, primerApellido, segundoApellido, teléfono, ciudad, dirección, canal]
const CLIENTES = [
  ['Paula Andrea', 'Rueda', 'Mantilla', '3000000301', 'Bogotá', 'Cra 19 # 104-32, apto 501, Bogotá', 'whatsapp'],
  ['Daniel', 'Serrano', 'Ardila', '3000000302', 'Bucaramanga', 'Cl 52 # 31-18, Cabecera, Bucaramanga', 'instagram'],
  ['Luisa Fernanda', 'Pinzón', 'Gómez', '3000000303', 'Medellín', 'Cra 80 # 34-12, Laureles, Medellín', 'whatsapp'],
  ['Jorge Andrés', 'Mantilla', 'Ruiz', '3000000304', 'Floridablanca', 'Cl 200 # 15-40, Cañaveral, Floridablanca', 'whatsapp'],
  ['Silvia Juliana', 'Ortiz', 'Prada', '3000000305', 'Cali', 'Av 4N # 17-55, Versalles, Cali', 'instagram'],
  ['Camilo', 'Reyes', 'Duarte', '3000000306', 'Barranquilla', 'Cra 51B # 84-120, Barranquilla', 'whatsapp'],
  ['Natalia', 'Quintero', 'Vega', '3000000307', 'Bogotá', 'Cl 140 # 11-45, Cedritos, Bogotá', 'instagram'],
  ['Felipe', 'Cáceres', 'Rincón', '3000000308', 'Bucaramanga', 'Cra 27 # 45-60, Sotomayor, Bucaramanga', 'whatsapp'],
  ['Andrea Carolina', 'Suárez', 'Peña', '3000000309', 'Pereira', 'Cl 14 # 23-18, Pinares, Pereira', 'instagram'],
  ['Mauricio', 'Velandia', 'Toloza', '3000000310', 'Cúcuta', 'Av 0 # 11-60, Caobos, Cúcuta', 'whatsapp'],
  ['Valeria', 'Gutiérrez', 'Arenas', '3000000311', 'Medellín', 'Cl 9 # 43B-30, El Poblado, Medellín', 'instagram'],
  ['Sergio', 'Plata', 'Moreno', '3000000312', 'Bucaramanga', 'Cl 36 # 27-50, Bucaramanga', 'whatsapp'],
];

const PIPELINE = {
  nombre: 'Ventas por chat',
  descripcion: 'Del primer mensaje por WhatsApp o Instagram a la entrega y la recompra.',
  equipo: 'contact_center',
  tipoPersona: 'lead',
  etapas: [
    { nombre: 'Nuevo', color: '#B08968' },
    { nombre: 'Asesorando talla', color: '#9C5A32' },
    { nombre: 'Pedido creado', color: '#7F5539' },
    { nombre: 'Pago/confirmación', color: '#B45309' },
    { nombre: 'Despachado', color: '#57534E' },
    { nombre: 'Entregado', color: '#4D7C0F' },
    { nombre: 'Recompra', color: '#C2410C' },
  ],
};

// [nombre, teléfono, canal, nota, etapa (índice)]
const LEADS = [
  ['Mónica Ardila', '3000000401', 'instagram', 'Preguntó por los tenis blancos en talla 38 y si se pueden lavar.', 1],
  ['Julián Bautista', '3000000402', 'whatsapp', 'Vio el botín Chelsea miel en Instagram; pregunta envío a Bogotá.', 0],
  ['Karen Rojas', '3000000403', 'instagram', 'Duda entre 37 y 38 en la sandalia de tacón; su pie mide 24 cm.', 1],
  ['Hernán Duarte', '3000000404', 'whatsapp', 'Pidió foto del Oxford negro y si lo hay en 42.', 0],
  ['Lorena Pabón', '3000000405', 'instagram', 'Compró la baleta negra hace dos meses; candidata a la colección nueva.', 6],
  ['Óscar Villamizar', '3000000406', 'whatsapp', 'Recibió las botas de cuero; dejó buena reseña.', 5],
  ['Diana Carrillo', '3000000407', 'instagram', 'Pedido de sandalias planas con contraentrega en Cúcuta; esperando confirmación.', 3],
  ['Iván Mejía', '3000000408', 'whatsapp', 'Recompra: le gustaron los tenis de lona y quiere otro color.', 6],
];

// [índice cliente, [[código, cantidad, «color talla»]], método, estado envío, transportadora, guía, costo envío]
const PEDIDOS = [
  [0, [['TBC', 1, 'Blanco 38']], 'mercadopago', 'entregado', 'Coordinadora', '73950012874', 14000],
  [2, [['MOC', 1, 'Miel 37']], 'contraentrega', 'entregado', 'Coordinadora', '73950013502', 14000],
  [4, [['SPF', 1, 'Vino 36']], 'mercadopago', 'entregado', 'Servientrega', '2178502214', 16000],
  [5, [['TRN', 1, 'Negro 42']], 'contraentrega', 'en_transito', 'Servientrega', '2178503390', 16000],
  [6, [['BCH', 1, 'Miel 38'], ['BAL', 1, 'Negro 37']], 'mercadopago', 'despachado', 'Coordinadora', '73950014417', 0],
  [8, [['STC', 1, 'Nude 37']], 'contraentrega', 'despachado', 'Interrapidísimo', '240019876532', 18000],
  [1, [['OXF', 1, 'Café 41']], 'mercadopago', 'preparando', null, null, 8000],
  [3, [['TBC', 1, 'Blanco 40']], 'contraentrega', 'por_confirmar', null, null, 8000],
  [9, [['SPL', 2, 'Miel 38']], 'contraentrega', 'por_confirmar', null, null, 18000],
  [10, [['TPL', 1, 'Blanco hueso 37']], 'mercadopago', 'confirmado', null, null, 14000],
  [11, [['BCO', 1, 'Café oscuro 41']], 'contraentrega', 'confirmado', null, null, 8000],
];

"""
s = s.replace(viejo_pers, nuevo_pers)

# --- negocio
s = s.replace("cuenta = cuentas.find((c) => c.nombre === 'Nativa Moda') ?? cuentas[0];", "cuenta = cuentas.find((c) => c.nombre === 'Calzado Rivera') ?? cuentas[0];")
s = s.replace("""    nombre: 'Nativa Moda',
    ciudad: 'Medellín',
    departamento: 'Antioquia',
    emailContacto: 'hola@nativamoda.ejemplo.test',
    notas: 'Tienda de ropa en línea (WhatsApp e Instagram). Despachos desde Medellín; showroom en Laureles con cita.',""",
"""    nombre: 'Calzado Rivera',
    ciudad: 'Bucaramanga',
    departamento: 'Santander',
    emailContacto: 'hola@calzadorivera.ejemplo.test',
    notas: 'Tienda de calzado (WhatsApp e Instagram). Despachos desde Bucaramanga a todo el país; tienda en Cabecera.',""")
s = s.replace("// ---------- Servicios (catálogo de prendas) ----------\nconsole.log('Catálogo de prendas…');", "// ---------- Servicios (catálogo de calzado) ----------\nconsole.log('Catálogo de calzado…');")
s = s.replace("const codigo = `NAT${prefijo}`;", "const codigo = `RIV${prefijo}`;")
s = s.replace("ademas: 'Antes de confirmar talla o color, consulta el stock real. Envío gratis desde $300.000.',", "ademas: 'Antes de confirmar talla o color, consulta el stock real. Envío gratis desde $250.000.',")
s = s.replace("// El negocio de ejemplo de la instalación: sus servicios se apagan (no se borran) para que todo sea de Nativa Moda.", "// El negocio de ejemplo de la instalación: sus servicios se apagan (no se borran) para que todo sea de Calzado Rivera.")
s = s.replace("startsWith('NAT')", "startsWith('RIV')")
s = s.replace("console.log(`  ${servicioPorCodigo.size} prendas en el catálogo`);", "console.log(`  ${servicioPorCodigo.size} referencias en el catálogo`);")
s = s.replace("const bodegaMedellin = await bodega('Bodega Medellín', 'principal');\nconst showroom = await bodega('Showroom Laureles', 'secundaria');",
              "const bodegaMedellin = await bodega('Bodega Bucaramanga', 'principal');\nconst showroom = await bodega('Tienda Cabecera', 'secundaria');")
s = s.replace("casaComercial: 'Nativa Moda',", "casaComercial: 'Calzado Rivera',")
s = s.replace("registroSanitario: 'No aplica (prenda de vestir)',", "registroSanitario: 'No aplica (calzado)',")
s = s.replace("lote: 'COL-2026', vence: '2030-12-31',\n            proveedor: 'Taller Nativa', sinCosto: false, nota: 'Inventario inicial de la colección',",
              "lote: 'COL-2026', vence: '2030-12-31',\n            proveedor: 'Fábrica Rivera', sinCosto: false, nota: 'Inventario inicial (catalogo-calzado-rivera.xlsx)',")
s = s.replace("console.log('Inventario por talla y color…');", "console.log('Inventario por talla (35 a 42) y color…');")
s = s.replace("""  { alcance: 'catalogo', publico: 'todos', mencion: 'puede_ofrecer', descripcion: '10 % de descuento en la segunda prenda del mismo pedido (se descuenta la de menor valor).', codigo: null },
  { alcance: 'catalogo', publico: 'todos', mencion: 'si_pregunta', descripcion: 'Envío gratis a toda Colombia en compras desde $300.000.', codigo: null },
  { alcance: 'catalogo', publico: 'nuevos', mencion: 'si_pregunta', descripcion: '10 % de descuento en la primera compra para quien tenga el código de bienvenida de Nativa Moda.', codigo: 'BIENVENIDA10' },""",
"""  { alcance: 'catalogo', publico: 'todos', mencion: 'puede_ofrecer', descripcion: '15 % de descuento en el segundo par del mismo pedido (se descuenta el de menor valor).', codigo: null },
  { alcance: 'catalogo', publico: 'todos', mencion: 'si_pregunta', descripcion: 'Envío gratis a toda Colombia en compras desde $250.000.', codigo: null },""")

# --- quita la ejecución de la IA
ia_exec = entre(s, "// ---------- IA: conocimiento, comportamiento y datos del negocio ----------", "// ---------- Clientes ----------")
s = s.replace(ia_exec, "")

# --- pedidos: sin la numeración forzada del #1023
viejo_ped = entre(s, "const yaPedidos = await intentar('envíos', pedidosExistentes);", "// ---------- Campaña de recompra")
nuevo_ped = """const yaPedidos = await intentar('envíos', pedidosExistentes);
let pedidosNuevos = 0;
if (yaPedidos === null) {
  console.log('  (la API de envíos aún no responde: vuelve a correr el script más tarde)');
} else if (yaPedidos.length >= PEDIDOS.length) {
  console.log(`  ya están cargados (${yaPedidos.length} pedidos con envío)`);
} else if (servicioPorCodigo.size === CATALOGO.length && clientes.every(Boolean)) {
  for (const p of PEDIDOS) if (await intentar('pedido', () => crearPedido(p))) pedidosNuevos += 1;
  console.log(`  ${pedidosNuevos} pedidos nuevos`);
} else {
  fallos += 1;
  console.warn('  ! faltan referencias o clientes: no se crean pedidos');
}

"""
s = s.replace(viejo_ped, nuevo_ped)
s = s.replace("mensaje: 'Hola, te escribe Sofi de Nativa Moda. Llegó la colección nueva y nos acordamos de ti. ¿Te mando fotos de lo que te puede gustar? Si compras dos prendas, la segunda tiene 10 % de descuento.',",
              "mensaje: 'Hola, te escribe Lina de Calzado Rivera. Llegaron referencias nuevas y nos acordamos de ti. ¿Te mando fotos en tu talla? Si llevas dos pares, el segundo tiene 15 % de descuento.',")

# --- resumen
viejo_res = entre(s, "const vs = await intentar('variantes', () => api('GET', '/tienda/variantes'));", "resumen.material =")
nuevo_res = """const vs = await intentar('variantes', () => api('GET', '/tienda/variantes'));
if (vs) {
  resumen.variantes = lista(vs).length;
  const tb40 = lista(vs).find((v) => v.sku === 'TBC-BLA-40');
  resumen['TBC-BLA-40'] = tb40 ? tb40.existencias : 'sin variante';
}
const envs = await intentar('envíos', () => api('GET', '/tienda/envios'));
if (envs) resumen.pedidos = lista(envs).length;
"""
s = s.replace(viejo_res, nuevo_res)
s = s.replace("console.log(fallos === 0 ? '\\nListo: Nativa Moda cargada.'", "console.log(fallos === 0 ? '\\nListo: Calzado Rivera cargada.'")
s = s.replace("resumen.servicios = lista(await api('GET', '/servicios/catalogo')).filter((s) => String(s.codigo ?? '').startsWith('NAT')).length;",
              "resumen.referencias = lista(await api('GET', '/servicios/catalogo')).filter((s) => String(s.codigo ?? '').startsWith('RIV')).length;")
assert "Nativa" not in s and "NATIVA" not in s, [l for l in s.splitlines() if "ativa" in l]
open(M + "datos-rivera.mjs", "w", encoding="utf-8").write(s)
print("datos-rivera.mjs", len(s.splitlines()), "líneas")
