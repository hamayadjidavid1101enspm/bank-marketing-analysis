from pathlib import Path
import re
import textwrap
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

BASE_DIR = Path(__file__).resolve().parent
MD_PATH = BASE_DIR / 'guide_analyse_marketing_bancaire.md'
PDF_PATH = BASE_DIR / 'guide_analyse_marketing_bancaire.pdf'

PAGE_W, PAGE_H = 8.27, 11.69
LEFT = 0.08
RIGHT = 0.92
TOP = 0.96
BOTTOM = 0.05
TEXT_COLOR = '#1f2937'
HEADING_COLOR = '#0f4c81'
CODE_COLOR = '#374151'
TABLE_COLOR = '#374151'

def wrap_lines(text, width):
    return textwrap.wrap(text, width=width, replace_whitespace=False, drop_whitespace=False) or ['']

class Renderer:
    def __init__(self, pdf):
        self.pdf = pdf
        self.fig = None
        self.ax = None
        self.y = TOP
        self.new_page()

    def new_page(self):
        if self.fig is not None:
            self.pdf.savefig(self.fig, bbox_inches='tight')
            plt.close(self.fig)
        self.fig, self.ax = plt.subplots(figsize=(PAGE_W, PAGE_H))
        self.ax.set_axis_off()
        self.y = TOP

    def ensure_space(self, needed):
        if self.y - needed < BOTTOM:
            self.new_page()

    def add_blank(self, height=0.012):
        self.y -= height
        if self.y < BOTTOM:
            self.new_page()

    def add_text_block(self, text, size=11, weight='normal', color=TEXT_COLOR, family='DejaVu Sans',
                       width=92, line_height=0.020, x=LEFT):
        lines = wrap_lines(text, width)
        needed = line_height * max(1, len(lines))
        self.ensure_space(needed)
        for line in lines:
            self.ax.text(x, self.y, line, fontsize=size, fontweight=weight, color=color,
                         family=family, va='top', ha='left')
            self.y -= line_height

    def add_heading(self, text, level):
        if level == 1:
            self.add_blank(0.01)
            self.add_text_block(text, size=20, weight='bold', color=HEADING_COLOR, width=55, line_height=0.030)
            self.add_blank(0.008)
            self.ax.hlines(self.y + 0.005, LEFT, RIGHT, colors=HEADING_COLOR, linewidth=1.5, transform=self.ax.transAxes)
            self.add_blank(0.015)
        elif level == 2:
            self.add_blank(0.01)
            self.add_text_block(text, size=15, weight='bold', color=HEADING_COLOR, width=70, line_height=0.025)
            self.add_blank(0.008)
        else:
            self.add_blank(0.006)
            self.add_text_block(text, size=12.5, weight='bold', color=HEADING_COLOR, width=78, line_height=0.022)
            self.add_blank(0.004)

    def add_bullet(self, text):
        wrapped = wrap_lines(text, 84)
        needed = 0.020 * len(wrapped)
        self.ensure_space(needed)
        for i, line in enumerate(wrapped):
            prefix = '- ' if i == 0 else '  '
            self.ax.text(LEFT, self.y, prefix + line, fontsize=11, color=TEXT_COLOR,
                         family='DejaVu Sans', va='top', ha='left')
            self.y -= 0.020

    def add_numbered(self, text, marker):
        wrapped = wrap_lines(text, 82)
        needed = 0.020 * len(wrapped)
        self.ensure_space(needed)
        for i, line in enumerate(wrapped):
            prefix = f'{marker} ' if i == 0 else '   '
            self.ax.text(LEFT, self.y, prefix + line, fontsize=11, color=TEXT_COLOR,
                         family='DejaVu Sans', va='top', ha='left')
            self.y -= 0.020

    def add_code(self, text):
        self.add_text_block(text, size=9.5, color=CODE_COLOR, family='DejaVu Sans Mono', width=92, line_height=0.017)

    def add_table_line(self, text):
        self.add_text_block(text, size=9.5, color=TABLE_COLOR, family='DejaVu Sans Mono', width=90, line_height=0.018)

    def add_image(self, image_path, caption):
        resolved = (MD_PATH.parent / image_path).resolve()
        if not resolved.exists():
            self.add_text_block(f'[Image introuvable: {image_path}]', size=10, color='#b91c1c', width=88)
            self.add_blank(0.01)
            return
        self.new_page()
        img = plt.imread(resolved)
        self.ax.text(0.5, 0.96, caption, fontsize=15, fontweight='bold', color=HEADING_COLOR,
                     ha='center', va='top', transform=self.ax.transAxes)
        self.ax.imshow(img, extent=(0.07, 0.93, 0.14, 0.85), aspect='auto')
        self.ax.text(0.5, 0.08, f'Figure : {caption}', fontsize=10, color=TEXT_COLOR,
                     ha='center', va='bottom', transform=self.ax.transAxes)
        self.new_page()

    def finish(self):
        if self.fig is not None:
            self.pdf.savefig(self.fig, bbox_inches='tight')
            plt.close(self.fig)
            self.fig = None


def render_markdown_to_pdf(md_path, pdf_path):
    image_re = re.compile(r'^!\[(.*?)\]\((.*?)\)$')
    numbered_re = re.compile(r'^(\d+)\.\s+(.*)$')
    in_code = False

    lines = md_path.read_text(encoding='utf-8').splitlines()
    with PdfPages(pdf_path) as pdf:
        r = Renderer(pdf)
        for raw_line in lines:
            line = raw_line.rstrip('\n')
            stripped = line.strip()

            if stripped.startswith('```'):
                in_code = not in_code
                r.add_blank(0.004)
                continue

            if in_code:
                r.add_code(line)
                continue

            if not stripped:
                r.add_blank(0.010)
                continue

            img_match = image_re.match(stripped)
            if img_match:
                caption, image_path = img_match.groups()
                r.add_image(image_path, caption)
                continue

            if stripped.startswith('# '):
                r.add_heading(stripped[2:].strip(), level=1)
                continue

            if stripped.startswith('## '):
                r.add_heading(stripped[3:].strip(), level=2)
                continue

            if stripped.startswith('### '):
                r.add_heading(stripped[4:].strip(), level=3)
                continue

            if stripped.startswith('- '):
                r.add_bullet(stripped[2:].strip())
                continue

            num_match = numbered_re.match(stripped)
            if num_match:
                marker, content = num_match.groups()
                r.add_numbered(content, marker + '.')
                continue

            if '|' in stripped:
                r.add_table_line(stripped)
                continue

            r.add_text_block(stripped, size=11, color=TEXT_COLOR, width=92, line_height=0.020)

        r.finish()


if __name__ == '__main__':
    render_markdown_to_pdf(MD_PATH, PDF_PATH)
    print(PDF_PATH)
