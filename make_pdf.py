"""Genere le PDF imprimable A4 a partir du Markdown source (fpdf2)."""
import io
import sys

from fpdf import FPDF

SRC = sys.argv[1] if len(sys.argv) > 1 else 'Actualite_SESAME_juin-decembre_2026.md'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'Actualite_SESAME_juin-decembre_2026.pdf'

REPL = {
    '€': ' euros', '’': "'", '‘': "'", '“': '"', '”': '"',
    '–': '-', '—': '-', '…': '...', 'œ': 'oe', 'Œ': 'OE',
    '−': '-', ' ': ' ', ' ': ' ',
    'č': 'c', 'Č': 'C', 'ś': 's', 'Ś': 'S', 'ń': 'n', 'Ń': 'N',
    'ž': 'z', 'Ž': 'Z', 'ł': 'l', 'Ł': 'L', '→': '->',
}


def san(s):
    for k, v in REPL.items():
        s = s.replace(k, v)
    return s.encode('latin-1', 'replace').decode('latin-1')


class Doc(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font('helvetica', 'I', 8)
            self.set_text_color(110, 110, 110)
            self.cell(0, 5, san('Actualité SESAME - Enjeux contemporains - juin à décembre 2026'),
                      align='C', new_x='LMARGIN', new_y='NEXT')
            self.ln(2)

    def footer(self):
        self.set_y(-12)
        self.set_font('helvetica', 'I', 8)
        self.set_text_color(110, 110, 110)
        self.cell(0, 5, f'Page {self.page_no()}/{{nb}}', align='C')


pdf = Doc('P', 'mm', 'A4')
pdf.set_margins(16, 16, 16)
pdf.set_auto_page_break(True, margin=18)
pdf.alias_nb_pages()
pdf.add_page()
W = pdf.w - pdf.l_margin - pdf.r_margin


def para(text, size=10, style='', color=(0, 0, 0), indent=0, h=5):
    pdf.set_font('helvetica', style, size)
    pdf.set_text_color(*color)
    pdf.set_x(pdf.l_margin + indent)
    pdf.multi_cell(W - indent, h, san(text), markdown=True)
    pdf.set_text_color(0, 0, 0)


for raw in io.open(SRC, encoding='utf-8').read().split('\n'):
    line = raw.rstrip()
    if not line.strip():
        pdf.ln(1.5)
        continue
    if line.strip() == '---':
        pdf.ln(1)
        pdf.set_draw_color(180, 180, 180)
        pdf.line(pdf.l_margin, pdf.get_y(), pdf.l_margin + W, pdf.get_y())
        pdf.ln(3)
        continue
    if line.startswith('# '):
        pdf.ln(2)
        para(line[2:], size=20, style='B', color=(20, 40, 90), h=9)
        continue
    if line.startswith('## '):
        pdf.ln(4)
        para(line[3:], size=14, style='B', color=(20, 40, 90), h=7)
        continue
    if line.startswith('### '):
        pdf.ln(2.5)
        para(line[4:], size=11.5, style='B', color=(40, 40, 40), h=6)
        continue
    if line.startswith('- '):
        para('- ' + line[2:], size=10, indent=4, h=4.8)
        continue
    if 'http' in line:
        para(line, size=8.5, color=(0, 60, 140), indent=4, h=4.2)
        continue
    para(line, size=10, h=4.8)

pdf.output(OUT)
print('PDF genere :', OUT, '- pages :', pdf.page_no())
