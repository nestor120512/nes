# Llena la declaración de conflictos de interés (XXI Congreso Colombiano de Reumatología) para cada póster,
# sobre la hoja membreteada original (logo y ondas), con el mismo texto del formato y la tabla de firmas en la página 2.
import sys, io
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Frame, Spacer, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib import colors
BLANK, OUTDIR = sys.argv[1:3]
FECHA = '4 de diciembre de 2026'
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
NO = ('Los autores cuyos nombres se encuentran listados abajo, certifican que <b>NO</b> tienen afiliaciones o compromisos con alguna organización o entidad '
      'con algún interés financiero (como honorarios, becas educativas, participación en grupos de conferencistas, membresías, empleo, consultorías, '
      'propiedad de acciones o similares), o un interés no financiero (como relaciones personales o profesionales, afiliaciones o creencias) '
      'relacionado con las materias discutidas en este trabajo.')
SI = NO.replace('<b>NO</b>', '<b>SÍ</b>').replace('organización o entidad con', 'organización o entidad, con').replace('creencias) relacionado', 'creencias), relacionado')
FIN = 'Esta declaración es firmada por todos los autores para indicar acuerdo con la veracidad de la información de este documento.'
NAVY = colors.HexColor('#1B3D7A'); INK = colors.HexColor('#1A1A1A'); GRID = colors.HexColor('#9AA8BC')
base = ParagraphStyle('b', fontName='Helvetica', fontSize=10.5, leading=13.6, textColor=INK, alignment=TA_JUSTIFY)
lab = ParagraphStyle('l', parent=base, alignment=0)
fill = ParagraphStyle('f', parent=base, alignment=0, textColor=NAVY, fontName='Helvetica-Bold')
head = ParagraphStyle('h', parent=base, fontName='Helvetica-Bold', fontSize=12, alignment=TA_CENTER)
sub = ParagraphStyle('s', parent=head, fontSize=11)
cell = ParagraphStyle('c', parent=base, alignment=0)
cellh = ParagraphStyle('ch', parent=cell, fontName='Helvetica-Bold', textColor=colors.white)
def tabla(rows, widths, rowh):
    t = Table(rows, colWidths=widths, rowHeights=[22] + [rowh] * (len(rows) - 1))
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), NAVY), ('GRID', (0, 0), (-1, -1), 0.7, GRID),
        ('BACKGROUND', (0, 1), (-1, -1), colors.white), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'), ('LEFTPADDING', (0, 0), (-1, -1), 8)]))
    return t
def render(flow, W, H, top, bottom):
    buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(W, H))
    f = Frame(25, bottom, W - 50, H - top - bottom, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, showBoundary=0)
    rest = f.addFromList(flow, c); c.save(); buf.seek(0)
    assert not flow, 'el contenido no cupo en la página'
    return PdfReader(buf).pages[0]
for slug, title, authors in POSTERS:
    p1 = PdfReader(BLANK).pages[0]; W, H = float(p1.mediabox.width), float(p1.mediabox.height)
    S = lambda h: Spacer(1, h)
    flow1 = [Paragraph('DECLARACIÓN DE CONFLICTOS DE INTERÉS', head), S(16),
             Paragraph(f'Fecha: <font color="#1B3D7A"><b>{FECHA}</b></font>', lab), S(9),
             Paragraph('Título del trabajo:', lab), S(2), Paragraph(title, fill), S(12),
             Paragraph(NO, base), S(9), Paragraph('Nombre de los autores:', lab), S(2), Paragraph(', '.join(authors) + '.', fill), S(12),
             Paragraph(SI, base), S(8),
             tabla([[Paragraph('Nombre de los autores', cellh), Paragraph('Tipo de conflicto', cellh)],
                    [Paragraph('<font color="#1B3D7A"><b>Ninguno</b></font>', cell), Paragraph('<font color="#1B3D7A"><b>No aplica</b></font>', cell)]],
                   [(W - 50) * 0.55, (W - 50) * 0.45], 20), S(12),
             Paragraph(FIN + ' <i>(Firmas en la página 2).</i>', base)]
    p1.merge_page(render(flow1, W, H, 238, 70))
    p2 = PdfReader(BLANK).pages[0]
    flow2 = [Paragraph('DECLARACIÓN DE CONFLICTOS DE INTERÉS', head), S(4), Paragraph('Firmas de los autores', sub), S(16),
             Paragraph('Título del trabajo:', lab), S(2), Paragraph(title, fill), S(16),
             tabla([[Paragraph('Nombre del autor', cellh), Paragraph('Firma', cellh)]] + [[Paragraph(a, cell), ''] for a in authors],
                   [(W - 50) * 0.5, (W - 50) * 0.5], 42), S(14),
             Paragraph(f'Fecha: {FECHA}', lab)]
    p2.merge_page(render(flow2, W, H, 238, 70))
    w = PdfWriter(); w.add_page(p1); w.add_page(p2)
    w.write(f'{OUTDIR}/Conflictos_interes_{slug}.pdf'); print('ok', slug)
