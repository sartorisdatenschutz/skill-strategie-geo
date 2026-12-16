"""Gemeinsame Hilfen für erhebung.py und build_dashboard.py."""
import csv
import io
import os
import re
import sys
from math import sqrt


def warnung(text):
    print(f'Warnung: {text}', file=sys.stderr)


def lies_csv(pfad, pflicht=()):
    """CSV mit Komma, Semikolon oder Tabulator lesen, als UTF-8 (auch mit BOM) oder Windows-1252.

    Ergebnis: Liste der nicht leeren Zeilen; None, wenn die Datei fehlt oder
    eine Pflichtspalte nicht gefunden wird (mit Warnung).
    """
    if not os.path.exists(pfad):
        return None
    name = os.path.basename(pfad)
    with open(pfad, 'rb') as f:
        roh = f.read()
    try:
        text = roh.decode('utf-8-sig')
    except UnicodeDecodeError:
        text = roh.decode('cp1252', errors='replace')
    kopf = text.lstrip('\r\n').split('\n', 1)[0]
    trenner = max(',;\t', key=kopf.count)
    leser = csv.DictReader(io.StringIO(text.lstrip('\r\n'), newline=''), delimiter=trenner)
    leser.fieldnames = [(s or '').strip().lower() for s in (leser.fieldnames or [])]
    fehlt = [s for s in pflicht if s not in leser.fieldnames]
    if fehlt:
        warnung(f'{name} nicht übernommen, Spalten fehlen: {", ".join(fehlt)}')
        return None
    zeilen = []
    for r in leser:
        if r.pop(None, None):
            warnung(f'{name}, Zeile {leser.line_num}: mehr Felder als Spalten, '
                    'Trennzeichen im Text in Anführungszeichen setzen')
        if any((v or '').strip() for v in r.values()):
            zeilen.append(r)
    return zeilen


def ja_nein(v):
    """True, False oder None (nicht bewertet)."""
    v = (v or '').strip().lower()
    if v in ('ja', 'j', 'oui', 'yes', 'y', 'true', '1'):
        return True
    if v in ('nein', 'n', 'non', 'no', 'false', '0'):
        return False
    return None


def zaehlwert(v):
    """'12 von 30' -> (12, 30), sonst None. Kein Schrägstrich: Excel macht daraus ein Datum."""
    m = re.fullmatch(r'\s*(\d+)\s*von\s*(\d+)\s*', v or '')
    if not m:
        return None
    k, n = int(m[1]), int(m[2])
    return (k, n) if 0 < n and k <= n else None


def wilson(k, n, z=1.96):
    """95-%-Intervall nach Wilson für k Treffer aus n unabhängigen Durchläufen."""
    p, d = k / n, 1 + z * z / n
    mitte = (p + z * z / (2 * n)) / d
    halb = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, mitte - halb), min(1.0, mitte + halb)


def anteil(werte):
    """Zählwerte zusammenfassen: '40 von 250 = 16 % (95 %: 12–21 %)'."""
    paare = [p for p in map(zaehlwert, werte) if p]
    n = sum(p[1] for p in paare)
    if not n:
        return 'nicht bewertet'
    k = sum(p[0] for p in paare)
    u, o = wilson(k, n)
    return f'{k} von {n} = {k / n:.0%} (95 %: {u * 100:.0f}–{o * 100:.0f} %)'.replace('%', ' %', 1)
