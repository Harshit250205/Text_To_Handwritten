from PIL import Image, ImageDraw, ImageFont
import textwrap
import random
import pyttsx3

text = """
this is an entire text without any special  lock button or any special character its not the best text but it is pretty simple lock button or any special character its not the best text but it is pretty simple lock button or any special character its not the best text but it is pretty simple
characters or caps within words as i would like everyone to be typing without reaching out their finger 
across the keyboard to search for that caps lock button or any special character its not the best text but it is pretty simple
""" * 4  # repeat for longer text

# A4 @ 300 DPI
A4_WIDTH, A4_HEIGHT = 2480, 3508
img = Image.new('RGB', (A4_WIDTH, A4_HEIGHT), 'white')
draw = ImageDraw.Draw(img)

# Margins
margin = 100
max_width = A4_WIDTH - 2*margin
max_height = A4_HEIGHT - 2*margin

# Start with big font and shrink until text fits
font_size = 150
while font_size > 10:
    font = ImageFont.truetype("DawningofaNewDay-Regular.ttf", font_size)
    
    # Wrap text approx
    lines = []
    for paragraph in text.split('\n'):
        wrapped = textwrap.wrap(paragraph, width=round(max_width / (font.getlength('a') or 1)))
        lines.extend(wrapped)
    
    # Total height
    total_height = sum([font.getbbox(line)[3] for line in lines]) + len(lines)*10
    
    if total_height <= max_height:
        break
    font_size -= 2

# Draw text line by line with handwriting effect
y = margin
line_spacing = 10
for line in lines:
    x = margin
    for char in line:
        # Random offsets for handwriting feel
        y_offset = random.randint(-3, 3)
        x_offset = random.randint(0, 2)
        draw.text((x, y + y_offset), char, fill=(0, 0, 138), font=font)
        x += font.getlength(char) + x_offset
    y += font.getbbox(line)[3] + line_spacing

img.save("Demo.png", dpi=(300,300))
engine = pyttsx3.init()
print("GENERATE SUCCESSFULLY")
engine.say("GENERATE  SUCCESSFULLY")  
engine.runAndWait()
