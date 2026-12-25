from PIL import Image, ImageDraw
import os
from settings import *


def draw_dotted_frame(draw, box, color=(210, 210, 210), dash_length=2, gap_length=3):
    """Draw a subtle dotted frame around one fixed-size symbol cell."""
    left, top, right, bottom = box
    step = dash_length + gap_length

    for x in range(left, right + 1, step):
        end_x = min(x + dash_length - 1, right)
        draw.line((x, top, end_x, top), fill=color)
        draw.line((x, bottom, end_x, bottom), fill=color)

    for y in range(top, bottom + 1, step):
        end_y = min(y + dash_length - 1, bottom)
        draw.line((left, y, left, end_y), fill=color)
        draw.line((right, y, right, end_y), fill=color)


filtered_text = [x for x in input().lower() if x in ABC]
n = len(filtered_text)
if n == 0:
    raise SystemExit('В тексте не найдено символов русского алфавита.')

rows, cols = golden_rectangle(n)
img_width = SYMBOL_WIDTH * cols
img_height = (SYMBOL_HEIGHT + VERT_MARGIN) * rows
img = Image.new('RGB', (img_width, img_height), (255, 255, 255))
draw = ImageDraw.Draw(img)


for i, letter in enumerate(filtered_text):
    x = (i % cols) * SYMBOL_WIDTH
    y = (i // cols) * (SYMBOL_HEIGHT + VERT_MARGIN)

    with Image.open(os.path.join(ALPHABET_DIR, f'{letter}.jpg')) as source:
        symbol = source.convert('RGB')
        # Keep every symbol inside the same maximum-size cell, even if an
        # alphabet image has slightly different dimensions.
        symbol.thumbnail((SYMBOL_WIDTH, SYMBOL_HEIGHT))
        symbol_x = x + (SYMBOL_WIDTH - symbol.width) // 2
        symbol_y = y + (SYMBOL_HEIGHT - symbol.height) // 2
        img.paste(symbol, (symbol_x, symbol_y))

    draw_dotted_frame(
        draw,
        (x, y, x + SYMBOL_WIDTH - 1, y + SYMBOL_HEIGHT - 1),
    )

img.save('encrypted_text.jpg', quality=95, subsampling=0)
