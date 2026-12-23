"""Draws the card again.  python3 -IB build/draw_card.py
Checks every file of this folder against MANIFEST.sha256, holds the words and the colors of the card against the tables (build/count.py), then a browser makes the picture out of build/card.html at twice its size, and the bytes are compared with CARD.png."""
import hashlib,shutil,subprocess,sys,tempfile
from pathlib import Path
H=Path(__file__).resolve().parent.parent; h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
M=H/'MANIFEST.sha256'
if M.exists():
    wrong=[l for l in M.read_text().splitlines() if l.strip() and h(H/l.split('  ',1)[1])!=l.split('  ',1)[0]]; print('files that differ from the list:',len(wrong))
    if wrong: sys.exit('card: FAIL, '+wrong[0])
if subprocess.run([sys.executable,'-IB',str(H/'build/count.py'),'--check'],stdout=subprocess.DEVNULL).returncode: sys.exit('card: FAIL, the tables do not carry the card')
B=next((b for b in map(shutil.which,('google-chrome','google-chrome-stable','chromium','chromium-browser','chrome')) if b),None)
if not B: sys.exit('card: no Chrome or Chromium found, open build/card.html in a browser, 1600 by 1900')
with tempfile.TemporaryDirectory() as t:
    o=Path(t)/'CARD.png'
    subprocess.run([B,'--headless=new','--disable-gpu','--no-first-run','--user-data-dir='+t+'/profile','--hide-scrollbars','--force-device-scale-factor=2','--window-size=1600,1900','--virtual-time-budget=2500','--screenshot='+str(o),(H/'build/card.html').as_uri()],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=90)
    if not o.exists(): sys.exit('card: FAIL, the browser made no picture')
    if not (H/'CARD.png').exists() or '--write' in sys.argv: shutil.copyfile(o,H/'CARD.png'); print('written')
    same=h(o)==h(H/'CARD.png'); print('the same bytes' if same else 'another picture, a different version of the browser can move single pixels, look at both'); print('card:','PASS' if same else 'DIFFERENT'); sys.exit(not same)
