// Resumen en Word para la convocatoria resumen-póster del XXI Congreso Colombiano de Reumatología (Asoreuma).
// Límite: 3.000 caracteres con espacios (sin título, autores ni filiaciones), menos 250 por cada tabla o figura (máximo 2).
const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, AlignmentType, Table, TableRow, TableCell, WidthType, ImageRun, BorderStyle, ShadingType } = require('docx');
const { execFileSync } = require('child_process');
const d = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const F = 'Arial';
const run = (r, size) => typeof r === 'string' ? new TextRun({ text: r, font: F, size }) : new TextRun({ font: F, size, ...r });
const P = (runs, o = {}) => new Paragraph({ alignment: o.align ?? AlignmentType.JUSTIFIED, spacing: { after: o.after ?? 120, before: o.before ?? 0, line: o.line ?? 276 },
  keepNext: o.keepNext, children: (Array.isArray(runs) ? runs : [runs]).map(r => run(r, o.size ?? 22)) });
const plain = p => (Array.isArray(p) ? p.map(r => typeof r === 'string' ? r : r.text).join('') : p);
const body = d.sections.map(([h, ps]) => [h, ...ps.map(plain)].join('\n')).join('\n');
const nAnx = (d.annexes || []).length, limit = 3000 - 250 * nAnx, chars = body.length;
const ch = [
  P({ text: d.title, bold: true }, { align: AlignmentType.CENTER, size: 26, after: 200 }),
  P(d.authors, { align: AlignmentType.CENTER, after: 80 }),
  ...d.affiliations.map(a => P(a, { align: AlignmentType.CENTER, size: 18, after: 30 })),
  P('', { after: 120 }),
];
for (const [h, ps] of d.sections) {
  ch.push(P({ text: h, bold: true }, { before: 120, after: 60, align: AlignmentType.LEFT, keepNext: true }));
  ps.forEach(p => ch.push(P(p)));
}
const cellBorder = { style: BorderStyle.SINGLE, size: 4, color: '8A9BB5' };
const borders = { top: cellBorder, bottom: cellBorder, left: cellBorder, right: cellBorder };
for (const a of d.annexes || []) {
  if (a.type === 'table') {
    ch.push(P({ text: a.title, bold: true }, { before: 240, after: 80, align: AlignmentType.LEFT, size: 20, keepNext: true }));
    const W = 9360, widths = a.colW.map(f => Math.round(W * f));
    const mk = (cells, head) => new TableRow({ tableHeader: head, children: cells.map((c, i) => new TableCell({ borders, width: { size: widths[i], type: WidthType.DXA },
      shading: head ? { type: ShadingType.CLEAR, color: 'auto', fill: '1F3D7A' } : (i === 0 ? { type: ShadingType.CLEAR, color: 'auto', fill: 'E7F3F0' } : undefined),
      margins: { top: 60, bottom: 60, left: 90, right: 90 },
      children: [P(head ? { text: c, bold: true, color: 'FFFFFF' } : (i === 0 ? { text: c, bold: true } : c), { size: 18, after: 0, line: 240, align: AlignmentType.LEFT })] })) });
    ch.push(new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: widths, rows: [mk(a.header, true), ...a.rows.map(r => mk(r, false))] }));
    if (a.note) ch.push(P(a.note, { size: 16, before: 60, after: 120, align: AlignmentType.LEFT }));
  } else {
    const [w, h] = execFileSync('python3', ['-I', '-c', 'import sys;from PIL import Image;print(*Image.open(sys.argv[1]).size)', a.path]).toString().trim().split(' ').map(Number);
    const wpx = 600, hpx = Math.round(wpx * h / w);
    const ext = a.path.toLowerCase().endsWith('.png') ? 'png' : 'jpg';
    ch.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 240, after: 60 }, keepNext: true,
      children: [new ImageRun({ type: ext, data: fs.readFileSync(a.path), transformation: { width: wpx, height: hpx }, altText: { title: a.caption.split('.')[0], description: a.caption, name: a.caption.split('.')[0] } })] }));
    ch.push(P(a.caption, { size: 18, after: 120, align: AlignmentType.LEFT }));
  }
}
if (d.refs && d.refs.length && !process.env.SIN_REFERENCIAS) {
  ch.push(P({ text: 'Referencias', bold: true }, { before: 240, after: 60, align: AlignmentType.LEFT, keepNext: true }));
  d.refs.forEach((r, i) => ch.push(P(`${i + 1}. ${r}`, { size: 18, after: 40, align: AlignmentType.LEFT })));
}
const doc = new Document({ styles: { default: { document: { run: { font: F, size: 22 } } } },
  sections: [{ properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } }, children: ch }] });
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[3], b); console.log((chars <= limit ? 'ok ' : 'EXCEDE ') + chars + ' de ' + limit + ' caracteres (' + nAnx + ' anexos)'); });
