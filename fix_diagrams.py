# -*- coding: utf-8 -*-
import re

with open('tao_cac_hinh_chuong_3.py', 'r', encoding='utf-8') as f:
    text = f.read()

# Add draw_centered_text before draw_stick_man
helper_code = '''def draw_centered_text(draw, xy, text, font, fill, line_spacing=4):
    cx, cy = xy
    sub_lines = str(text).split('\\n')
    line_heights = []
    line_widths = []
    for sl in sub_lines:
        bbox = draw.textbbox((0, 0), sl, font=font)
        line_widths.append(bbox[2] - bbox[0])
        line_heights.append(bbox[3] - bbox[1])
    total_h = sum(line_heights) + line_spacing * (len(sub_lines) - 1)
    curr_y = cy - total_h / 2
    for j, sl in enumerate(sub_lines):
        draw.text((cx - line_widths[j] / 2, curr_y), sl, fill=fill, font=font)
        curr_y += line_heights[j] + line_spacing

'''

text = helper_code + text

# In draw_stick_man:
text = text.replace(
    'draw.text((center_x, center_y + 55), label, fill=color, font=font_h2, anchor="mt")',
    'draw_centered_text(draw, (center_x, center_y + 65), label, font=font_h2, fill=color)'
)

# Replace any draw.text with anchor="mm" or "mt" when text contains \n
# Regex pattern: draw\.text\(\(([^)]+)\),\s*("[^"]*\\n[^"]*"),\s*([^)]*anchor="m[mt]"[^)]*)\)
def repl_draw(match):
    coords = match.group(1)
    txt = match.group(2)
    rest = match.group(3)
    # extract fill and font from rest
    fill_m = re.search(r'fill=([^,)]+)', rest)
    font_m = re.search(r'font=([^,)]+)', rest)
    fill = fill_m.group(1) if fill_m else '(15, 23, 42)'
    font = font_m.group(1) if font_m else 'font_text'
    return f'draw_centered_text(draw, ({coords}), {txt}, font={font}, fill={fill})'

# General regex for draw.text with anchor and \n in string
pattern = r'draw\.text\(\(([^)]+)\),\s*("[^"]*\\n[^"]*"),\s*([^)]+)\)'
text = re.sub(pattern, repl_draw, text)

# Also fix the use cases loop in gen_hinh_3_1
text = text.replace(
    'draw.text((cx, cy), name, fill=(15, 23, 42), font=font_text_bold, anchor="mm", align="center")',
    'draw_centered_text(draw, (cx, cy), name, font=font_text_bold, fill=(15, 23, 42))'
)
text = text.replace(
    'draw.text((x, 100), name, fill=(15, 23, 42), font=font_text_bold, anchor="mm", align="center")',
    'draw_centered_text(draw, (x, 100), name, font=font_text_bold, fill=(15, 23, 42))'
)

with open('tao_cac_hinh_chuong_3.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated tao_cac_hinh_chuong_3.py successfully!")

