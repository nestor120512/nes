# Llena el formato original de conflictos de interés (sin modificarlo): solo escribe fecha, título, autores y el autor que firma.
# Genera un PDF por póster y uno combinado con los cinco.
import sys, io
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit
ORIG, OUTDIR = sys.argv[1:3]
FECHA = '4 de diciembre de 2026'
FIRMA = 'Nestor Fabian Sanabria Duarte'
POSTERS = [
 ('Dermatomiositis', 'Dermatomiositis juvenil anti-Mi-2 de curso policíclico con respuesta repetida a inmunoglobulina intravenosa: reporte de caso',
  ['Nestor Fabian Sanabria Duarte', 'José Ángel Salas Siado', 'Sandra Sofía Sánchez Hernández', 'Juan Camilo Tafur Vidal']),
 ('Polineuropatia_LES_ANA_negativos', 'Polineuropatía sensitivo-motora axonal severa como manifestación incapacitante de lupus eritematoso sistémico con anticuerpos antinucleares negativos: reporte de caso',
  ['Jessica Morales Holguin', 'Nestor Fabian Sanabria Duarte', 'Jhonatan Padilla Navarro', 'Karen Milagros Pérez Molinares', 'José Ángel Salas Siado']),
 ('Infarto_esplenico_SAF', 'Infarto esplénico como manifestación de síndrome antifosfolípido con anticuerpos IgM aislados en lupus de inicio tardío: reporte de caso',
  ['Jhonatan Padilla Navarro', 'Nestor Fabian Sanabria Duarte', 'Jessica Morales Holguin', 'Edison Hernández Ebradh', 'José Ángel Salas Siado']),
 ('Lupus_discoide_diez_puntos', 'Lupus cutáneo con lupus sistémico de laboratorio: cuando diez puntos no cuentan toda la historia. Reporte de caso',
  ['Manuel Alejandro Pertuz Garcia', 'Nestor Fabian Sanabria Duarte', 'José Ángel Salas Siado']),
 ('Escleromalacia_perforante', 'Escleromalacia perforante grave sin enfermedad autoinmune sistémica identificable: un dilema terapéutico para el reumatólogo. Reporte de caso',
  ['Erlinda Esther Rivera Pertuz', 'Nestor Fabian Sanabria Duarte', 'José Ángel Salas Siado']),
]
INK = (0.08, 0.2, 0.45)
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
    put(25, 741, FIRMA, 'Helvetica-Bold', 10.5)
    c.save(); buf.seek(0); p.merge_page(PdfReader(buf).pages[0])
    w = PdfWriter(); w.add_page(p); w.write(f'{OUTDIR}/Conflictos_interes_{slug}.pdf')
    todos.add_page(p); print('ok', slug, round(size, 1))
todos.write(f'{OUTDIR}/Conflictos_interes_5_reportes_de_caso.pdf')
