#!/usr/bin/env python3
"""Erhebungsbogen für KI-Antworten anlegen und auswerten.

Das Skript fragt keine KI-Dienste ab und benötigt kein Netzwerk. Die Antworten
werden von Hand oder über eine offizielle API erhoben und eingetragen.

Aufruf:
    python3 erhebung.py plan <projektordner> --stufe 1
    python3 erhebung.py plan <projektordner> --stufe 2 --suchmaschinen "ChatGPT,Perplexity"
    python3 erhebung.py auswerten <projektordner>

plan       liest data/queries.csv und legt data/erhebungen.csv an, eine Zeile je Durchlauf.
           Stufe 1: bis zu 50 Anfragen, 5 Durchläufe (Quote über das Panel).
           Stufe 2: bis zu 10 P0-Anfragen, 30 Durchläufe (Quote je Anfrage).
           Eine vorhandene Datei wird nie überschrieben.
auswerten  liest data/erhebungen.csv und schreibt data/visibility.csv für das Dashboard.

Spalten von erhebungen.csv:
    query,moteur,mode,date,run,valide,mentionnee,recommandee,citee,position,
    sources_citees,acteurs_cites

valide/mentionnee/recommandee/citee: ja oder nein; leer = nicht bewertet.
mode: Weg der Abfrage, z. B. App oder API. Mehrere Quellen oder Namen mit | trennen.
"""
import argparse
import csv
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tabellen import anteil, ja_nein, lies_csv  # noqa: E402

SPALTEN = ['query', 'moteur', 'mode', 'date', 'run', 'valide', 'mentionnee',
           'recommandee', 'citee', 'position', 'sources_citees', 'acteurs_cites']
AUSGABE = ['query', 'moteur', 'mode', 'mentionnee', 'recommandee', 'citee', 'position',
           'sources_citees', 'acteurs_cites', 'runs', 'ungueltig', 'date']
STUFEN = {1: (50, 5), 2: (10, 30)}


def schreibe(pfad, spalten, zeilen, modus='w'):
    with open(pfad, modus, encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, spalten, delimiter=';')
        w.writeheader()
        w.writerows(zeilen)


def plan(a):
    data = os.path.join(a.projekt, 'data')
    ziel = os.path.join(data, 'erhebungen.csv')
    if os.path.exists(ziel):
        sys.exit(f'Abbruch: {ziel} besteht bereits. Zuerst auswerten und umbenennen.')
    rows = lies_csv(os.path.join(data, 'queries.csv'), ['query'])
    if not rows:
        sys.exit('Abbruch: data/queries.csv fehlt, ist leer oder hat keine Spalte query.')
    limit, laeufe = STUFEN[a.stufe]
    rows = [r for r in rows if (r.get('query') or '').strip()]
    if a.stufe == 2:
        rows = [r for r in rows if (r.get('priorite') or '').strip().upper() == 'P0']
        if not rows:
            sys.exit('Abbruch: Stufe 2 benötigt Anfragen mit priorite = P0.')
    else:
        rows.sort(key=lambda r: (r.get('priorite') or '').strip().upper() or 'P9')
    fragen = list(dict.fromkeys(
        (r.get('forme_posee') or '').strip() or r['query'].strip() for r in rows))
    weg = len(fragen) - limit
    fragen = fragen[:limit]
    motoren = list(dict.fromkeys(m.strip() for m in a.suchmaschinen.split(',') if m.strip()))
    if not motoren:
        sys.exit('Abbruch: keine Suchmaschine angegeben.')
    schreibe(ziel, SPALTEN, [
        {'query': q, 'moteur': m, 'run': i} for q in fragen for m in motoren
        for i in range(1, laeufe + 1)], 'x')
    print(f'Erhebungsbogen geschrieben: {ziel}')
    print(f'  Abfragen: {len(fragen)} Anfragen × {len(motoren)} Suchmaschinen × '
          f'{laeufe} Durchläufe = {len(fragen) * len(motoren) * laeufe}')
    if weg > 0:
        print(f'  {weg} Anfragen nicht aufgenommen (Obergrenze der Stufe {a.stufe}: {limit})')
    print('  Vor dem Start Aufwand und Kosten freigeben lassen.')


def auswerten(a):
    data = os.path.join(a.projekt, 'data')
    rows = lies_csv(os.path.join(data, 'erhebungen.csv'),
                    ['query', 'moteur', 'valide', 'mentionnee', 'recommandee', 'citee'])
    if not rows:
        sys.exit('Abbruch: data/erhebungen.csv fehlt, ist leer oder hat falsche Spalten.')
    gruppen, offen, unklar = {}, 0, 0
    for r in rows:
        roh = (r.get('valide') or '').strip()
        v = ja_nein(roh)
        if v is None:
            offen += not roh
            unklar += bool(roh)
            continue
        key = tuple((r.get(k) or '').strip() for k in ('query', 'moteur', 'mode'))
        gruppen.setdefault(key, []).append((v, r))
    if not gruppen:
        sys.exit('Abbruch: keine ausgefüllten Durchläufe (Spalte valide).')

    aus = []
    for (q, m, mode), paare in gruppen.items():
        gut = [r for v, r in paare if v]
        z = {'query': q, 'moteur': m, 'mode': mode, 'runs': len(gut),
             'ungueltig': len(paare) - len(gut)}
        for k in ('mentionnee', 'recommandee', 'citee'):
            w = [x for x in (ja_nein(r.get(k)) for r in gut) if x is not None]
            z[k] = f'{sum(w)} von {len(w)}' if w else ''
        pos = []
        for r in gut:
            try:
                pos.append(float((r.get('position') or '').replace(',', '.').lstrip('#')))
            except ValueError:
                pass
        z['position'] = f'{sum(pos) / len(pos):.1f}'.replace('.', ',') if pos else ''
        for k in ('sources_citees', 'acteurs_cites'):
            c = Counter(t for r in gut for t in
                        {s.strip() for s in (r.get(k) or '').split('|') if s.strip()})
            z[k] = ' | '.join(f'{n} ({x})' for n, x in c.most_common(5))
        tage = sorted({(r.get('date') or '').strip() for r in gut} - {''})
        z['date'] = tage[0] if len(tage) == 1 else (f'{tage[0]} bis {tage[-1]}' if tage else '')
        aus.append(z)
    ziel = os.path.join(data, 'visibility.csv')
    if os.path.exists(ziel) and not a.ersetzen:
        sys.exit(f'Abbruch: {ziel} besteht bereits. Umbenennen oder --ersetzen angeben.')
    schreibe(ziel, AUSGABE, aus)
    print(f'Auswertung geschrieben: {ziel}')

    for m, mode in dict.fromkeys((z['moteur'], z['mode']) for z in aus):
        teil = [z for z in aus if (z['moteur'], z['mode']) == (m, mode)]
        print(f'  {m}{" (" + mode + ")" if mode else ""}: {len(teil)} Anfragen')
        for k, l in (('mentionnee', 'erwähnt'), ('recommandee', 'empfohlen'),
                     ('citee', 'zitiert')):
            print(f'    {l}: {anteil([z[k] for z in teil])}')
    if offen:
        print(f'  Hinweis: {offen} Durchläufe noch nicht ausgefüllt.')
    if unklar:
        print(f'  Hinweis: {unklar} Durchläufe mit unklarem Wert in valide nicht gezählt.')


p = argparse.ArgumentParser(description='Erhebungsbogen anlegen und auswerten.')
sub = p.add_subparsers(dest='befehl', required=True)
s = sub.add_parser('plan')
s.add_argument('projekt')
s.add_argument('--stufe', type=int, choices=(1, 2), default=1)
s.add_argument('--suchmaschinen', default='ChatGPT,Gemini,Perplexity')
s.set_defaults(f=plan)
s = sub.add_parser('auswerten')
s.add_argument('projekt')
s.add_argument('--ersetzen', action='store_true', help='vorhandene visibility.csv ersetzen')
s.set_defaults(f=auswerten)
if __name__ == '__main__':
    args = p.parse_args()
    args.projekt = os.path.expanduser(args.projekt)
    args.f(args)
