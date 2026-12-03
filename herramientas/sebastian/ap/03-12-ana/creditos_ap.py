"""Audiencias preliminares · Presentación del curso (cm 6363): tarjeta «Expertos Fiscalía General de la Nación» con las dos expertas que
pidió Ana Salinas (documento del 3/12/2026; reunión del 2/12, min 0:05). Igual que en Justicia restaurativa (cm 6414). Solo cambia esa
tarjeta; las demás quedan como estaban. Uso: python3 creditos_ap.py <html entrada> <html salida>"""
import sys
from pathlib import Path
VIEJO = '<div class="creditos-grid"><div class="credito credito-ancho" style="--accent:#F6DDCB"><h3>Consultores expertos</h3>'
NUEVO = ('<div class="creditos-grid"><div class="credito credito-ancho" style="--accent:#CFE0D6"><h3>Expertos Fiscalía General de la Nación</h3>'
         '<p class="persona">Isabel Cristina León Henao</p><p class="persona">María Fernanda Coronado Gaitero</p></div>'
         '<div class="credito credito-ancho" style="--accent:#F6DDCB"><h3>Consultores expertos</h3>')
t = Path(sys.argv[1]).read_text(encoding='utf-8'); assert t.count(VIEJO) == 1
Path(sys.argv[2]).write_text(t.replace(VIEJO, NUEVO), encoding='utf-8'); print('ok')
