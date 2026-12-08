# Llena el formato original de conflictos de interés (sin modificarlo): solo escribe fecha, título y autores, en negro.
# Genera un PDF por póster y uno combinado con los cinco.
import sys, io
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit
ORIG, OUTDIR = sys.argv[1:3]
FECHA = '8 de diciembre de 2026'
FIRMA = 'Nestor Fabian Sanabria Duarte'
POSTERS = [
 ('LES_inicio_temprano', 'Lupus Eritematoso Sistémico de Inicio Temprano entre los 18 y 26 Años: Serie de Casos en Barranquilla',
  ['José Ángel Salas Siado', 'Karen Milagros Pérez Molinares', 'Edison Hernández Ebradh', 'Nestor Fabian Sanabria Duarte', 'Eyver Enrique Ibarra Olivella', 'María Fernanda Torres Ferias']),
]
INK = (0, 0, 0)
todos = PdfWriter()
for slug, title, authors in POSTERS:
    p = PdfReader(ORIG).pages[0]; W, H = float(p.mediabox.width), float(p.mediabox.top)   # la página empieza en y=8,58
    buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(W, H)); c.setFillColorRGB(*INK)
    def put(x, base, s, f='Helvetica', size=10.5): c.setFont(f, size); c.drawString(x, H - base, s)
    put(69, 292.6, FECHA)
    size = 8.6
    while len(simpleSplit(title, 'Helvetica-Bold', size, 598 - 133)) > 2: size -= 0.2
    for i, l in enumerate(simpleSplit(title, 'Helvetica-Bold', size, 598 - 133)): put(133, 319.4 + i * (size + 1.4), l, 'Helvetica-Bold', size)
    for i, l in enumerate(simpleSplit(', '.join(authors), 'Helvetica', 10.5, 573)): put(25, 458 + i * 13.5, l)
    c.save(); buf.seek(0); p.merge_page(PdfReader(buf).pages[0])
    w = PdfWriter(); w.add_page(p); w.write(f'{OUTDIR}/Conflictos_interes_{slug}.pdf')
    todos.add_page(p); print('ok', slug, round(size, 1))

