from pathlib import Path
import re
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(__file__).resolve().parent
SRC_PATH = BASE_DIR / 'guide_02_modelisation.md'
PDF_PATH = BASE_DIR / 'guide_02_modelisation.pdf'

PAGE_W = 1654
PAGE_H = 2339
LEFT = 120
RIGHT = 120
TOP = 120
BOTTOM = 120
MAX_WIDTH = PAGE_W - LEFT - RIGHT

COLORS = {
    'bg': 'white',
    'text': '#1f2937',
    'muted': '#4b5563',
    'title': '#0f4c81',
    'code': '#374151',
    'rule': '#93c5fd',
    'code_bg': '#f3f4f6',
}

FONT_PATHS = {
    'regular': [
        r'C:\Windows\Fonts\arial.ttf',
        r'C:\Windows\Fonts\segoeui.ttf',
    ],
    'bold': [
        r'C:\Windows\Fonts\arialbd.ttf',
        r'C:\Windows\Fonts\segoeuib.ttf',
    ],
    'mono': [
        r'C:\Windows\Fonts\consola.ttf',
        r'C:\Windows\Fonts\cour.ttf',
    ],
}


def load_font(kind, size):
    for path in FONT_PATHS[kind]:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

FONT_H1 = load_font('bold', 48)
FONT_H2 = load_font('bold', 34)
FONT_H3 = load_font('bold', 26)
FONT_BODY = load_font('regular', 24)
FONT_BULLET = load_font('regular', 24)
FONT_CODE = load_font('mono', 21)
FONT_SMALL = load_font('regular', 20)


def text_size(draw, text, font):
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


def wrap_text(draw, text, font, max_width):
    text = text.rstrip()
    if not text:
        return ['']
    words = text.split()
    if not words:
        return ['']
    lines = []
    current = words[0]
    for word in words[1:]:
        trial = current + ' ' + word
        w, _ = text_size(draw, trial, font)
        if w <= max_width:
            current = trial
        else:
            lines.append(current)
            current = word
    lines.append(current)
    return lines


def wrap_code(draw, text, font, max_width):
    if not text:
        return ['']
    lines = []
    current = ''
    for ch in text:
        trial = current + ch
        w, _ = text_size(draw, trial, font)
        if w <= max_width or not current:
            current = trial
        else:
            lines.append(current)
            current = ch
    if current:
        lines.append(current)
    return lines


class PdfBuilder:
    def __init__(self):
        self.pages = []
        self.page = None
        self.draw = None
        self.y = TOP
        self.page_number = 0
        self.new_page()

    def new_page(self):
        if self.page is not None:
            self._add_footer()
            self.pages.append(self.page)
        self.page = Image.new('RGB', (PAGE_W, PAGE_H), COLORS['bg'])
        self.draw = ImageDraw.Draw(self.page)
        self.y = TOP
        self.page_number += 1

    def _add_footer(self):
        footer = f'Guide 02.modelisation - page {self.page_number}'
        self.draw.line((LEFT, PAGE_H - 70, PAGE_W - RIGHT, PAGE_H - 70), fill=COLORS['rule'], width=2)
        self.draw.text((LEFT, PAGE_H - 58), footer, font=FONT_SMALL, fill=COLORS['muted'])

    def ensure_space(self, height):
        if self.y + height > PAGE_H - BOTTOM:
            self.new_page()

    def spacer(self, amount):
        self.y += amount

    def draw_lines(self, lines, font, fill, x=LEFT, line_gap=10):
        sample_h = text_size(self.draw, 'Ag', font)[1]
        total = len(lines) * (sample_h + line_gap)
        self.ensure_space(total)
        for line in lines:
            self.draw.text((x, self.y), line, font=font, fill=fill)
            self.y += sample_h + line_gap

    def heading1(self, text):
        lines = wrap_text(self.draw, text, FONT_H1, MAX_WIDTH)
        self.draw_lines(lines, FONT_H1, COLORS['title'], x=LEFT, line_gap=12)
        self.draw.line((LEFT, self.y + 6, PAGE_W - RIGHT, self.y + 6), fill=COLORS['title'], width=4)
        self.y += 28

    def heading2(self, text):
        self.y += 10
        lines = wrap_text(self.draw, text, FONT_H2, MAX_WIDTH)
        self.draw_lines(lines, FONT_H2, COLORS['title'], x=LEFT, line_gap=10)
        self.y += 6

    def heading3(self, text):
        self.y += 6
        lines = wrap_text(self.draw, text, FONT_H3, MAX_WIDTH)
        self.draw_lines(lines, FONT_H3, COLORS['title'], x=LEFT, line_gap=8)
        self.y += 4

    def paragraph(self, text):
        lines = wrap_text(self.draw, text, FONT_BODY, MAX_WIDTH)
        self.draw_lines(lines, FONT_BODY, COLORS['text'], x=LEFT, line_gap=8)
        self.y += 6

    def bullet(self, text, prefix='-'):
        bullet_width, _ = text_size(self.draw, prefix + ' ', FONT_BULLET)
        lines = wrap_text(self.draw, text, FONT_BULLET, MAX_WIDTH - bullet_width)
        sample_h = text_size(self.draw, 'Ag', FONT_BULLET)[1]
        total = len(lines) * (sample_h + 8)
        self.ensure_space(total)
        for idx, line in enumerate(lines):
            lead = prefix + ' ' if idx == 0 else '  '
            self.draw.text((LEFT, self.y), lead, font=FONT_BULLET, fill=COLORS['text'])
            self.draw.text((LEFT + bullet_width, self.y), line, font=FONT_BULLET, fill=COLORS['text'])
            self.y += sample_h + 8
        self.y += 4

    def code(self, text):
        lines = wrap_code(self.draw, text, FONT_CODE, MAX_WIDTH - 40)
        sample_h = text_size(self.draw, 'Ag', FONT_CODE)[1]
        block_h = len(lines) * (sample_h + 6) + 24
        self.ensure_space(block_h)
        self.draw.rounded_rectangle((LEFT, self.y, PAGE_W - RIGHT, self.y + block_h), radius=12, fill=COLORS['code_bg'])
        yy = self.y + 12
        for line in lines:
            self.draw.text((LEFT + 20, yy), line, font=FONT_CODE, fill=COLORS['code'])
            yy += sample_h + 6
        self.y += block_h + 10

    def finish(self, path):
        if self.page is not None:
            self._add_footer()
            self.pages.append(self.page)
            self.page = None
        first, rest = self.pages[0], self.pages[1:]
        first.save(path, 'PDF', resolution=150.0, save_all=True, append_images=rest)
        return len(self.pages)


def build_pdf(src_path, pdf_path):
    builder = PdfBuilder()
    in_code = False
    numbered_re = re.compile(r'^(\d+)\.\s+(.*)$')

    for raw in src_path.read_text(encoding='utf-8').splitlines():
        line = raw.rstrip('\n')
        stripped = line.strip()

        if stripped.startswith('```'):
            in_code = not in_code
            builder.spacer(6)
            continue

        if in_code:
            builder.code(line)
            continue

        if not stripped:
            builder.spacer(10)
            continue

        if stripped.startswith('# '):
            builder.heading1(stripped[2:].strip())
            continue

        if stripped.startswith('## '):
            builder.heading2(stripped[3:].strip())
            continue

        if stripped.startswith('### '):
            builder.heading3(stripped[4:].strip())
            continue

        if stripped.startswith('- '):
            builder.bullet(stripped[2:].strip(), prefix='-')
            continue

        m = numbered_re.match(stripped)
        if m:
            num, content = m.groups()
            builder.bullet(content, prefix=num + '.')
            continue

        builder.paragraph(stripped)

    pages = builder.finish(pdf_path)
    print(f'PDF_CREATED: {pdf_path}')
    print(f'PAGES: {pages}')


if __name__ == '__main__':
    build_pdf(SRC_PATH, PDF_PATH)
