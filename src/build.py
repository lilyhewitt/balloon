"""Rebuild index.html from template.html + sprites/ (all images are embedded)."""
import base64, io, json, os, re
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
SP = os.path.join(HERE, 'sprites')

def data_uri(path):
    mime = 'image/jpeg' if path.endswith('.jpg') else 'image/png'
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(path, 'rb').read()).decode())

def word_png(text, color=(169, 200, 255), cap=40):
    """Draw a line of text with the hand-drawn letters (used on the loading screen)."""
    names = {'.': 'dot'}
    glyphs, w = [], 0
    for ch in text:
        if ch == ' ':
            glyphs.append(None); w += int(cap * 0.42); continue
        im = Image.open(os.path.join(SP, 'g_%s.png' % names.get(ch, ch))).convert('RGBA')
        h = cap * (im.height + (62 - im.height) * 0.6) / 62 if ch != '.' else cap * im.height / 62
        g = im.resize((max(1, int(im.width * h / im.height)), max(1, int(h))), Image.LANCZOS)
        glyphs.append(g); w += g.width + int(cap * 0.07)
    out = Image.new('RGBA', (w + 20, int(cap * 1.6)), (0, 0, 0, 0)); x = 10; base = int(cap * 1.3)
    for g in glyphs:
        if g is None: x += int(cap * 0.42); continue
        col = Image.new('RGBA', g.size, color + (255,)); col.putalpha(g.getchannel('A'))
        out.alpha_composite(col, (x, base - g.height)); x += g.width + int(cap * 0.07)
    b = io.BytesIO(); out.save(b, 'PNG')
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()

src = {os.path.splitext(f)[0]: data_uri(os.path.join(SP, f)) for f in sorted(os.listdir(SP))}
t = open(os.path.join(HERE, 'template.html')).read()
t = t.replace('/*SPRITES*/', json.dumps(src)).replace('/*LOADINGIMG*/', word_png('BLOWING UP BALLOONS...'))
out = os.path.join(HERE, '..', 'index.html')
open(out, 'w').write(t)
# offline cache script, versioned by the game's content so phones pick up each new build
import hashlib
ver = hashlib.sha1(t.encode()).hexdigest()[:10]
sw = open(os.path.join(HERE, 'sw.template.js')).read().replace('/*VERSION*/', ver)
open(os.path.join(HERE, '..', 'sw.js'), 'w').write(sw)
print(os.path.getsize(out), 'sw', ver)
