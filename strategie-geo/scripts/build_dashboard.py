#!/usr/bin/env python3
"""Eigenständiges HTML-Dashboard der GEO-Strategie.

Liest die CSV-/JSON-Dateien aus <projekt>/data/ und erzeugt <projekt>/dashboard.html
(eine einzige Datei, offline zu öffnen, ohne Netzwerkzugriff).

Aufruf:
    python3 build_dashboard.py <projektordner> "Name der Marke"

Gelesene Dateien (alle optional, ein fehlender Reiter wird gemeldet, nie erfunden).
Die Spaltennamen sind technische Bezeichner und bleiben französisch; die Werte
werden auf Deutsch, Französisch und Englisch erkannt (ja/oui/yes, hoch/haute/high …):

  data/entity.json     {"marque","produit","categorie","icp","marche","langues",
                        "differenciateurs":[{"claim","preuve","statut"}],
                        "limites":[...], "acteurs":{"directs":[],"indirects":[],"alternatives":[]}}
  data/queries.csv     query,intention,priorite,chemin_citation,type_page,cluster,justification
  data/pages.csv       slug,titre,type,cluster,requete_cible,priorite,impact,effort,preuves_requises,bloque_par,statut
  data/proof.csv       affirmation,page,source,url_source,type,confiance,risque,action
  data/authority.csv   cible,type,pourquoi,sujet,preuve_a_fournir,angle,contact,statut
  data/data_assets.csv nom,question,dataset,methodologie,frequence,angle_presse,statut
  data/visibility.csv  query,moteur,mode,mentionnee,recommandee,citee,position,sources_citees,runs,date
                       (aus erhebung.py; Zählwerte wie „12 von 30“ oder ja/nein)

CSV-Dateien dürfen Komma, Semikolon oder Tabulator als Trennzeichen verwenden.
Fehlen Pflichtspalten, wird die Datei mit einer Warnung ausgelassen.

Kein Wert wird aus dem Nichts berechnet: Die Zähler zählen nur tatsächlich
vorhandene Zeilen. Eine fehlende Datei wird als „nicht erhoben“ angezeigt.
"""
import html, json, os, sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tabellen import anteil, ja_nein, lies_csv, warnung, wilson, zaehlwert  # noqa: E402

ROOT = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else '.')
BRAND = sys.argv[2] if len(sys.argv) > 2 else os.path.basename(ROOT.rstrip('/'))
DATA = os.path.join(ROOT, 'data')
OUT = os.path.join(ROOT, 'dashboard.html')




def esc(s):
    return html.escape(str(s) if s is not None else '')


def read_csv(name, *pflicht):
    return lies_csv(os.path.join(DATA, name), pflicht)


def read_json(name):
    p = os.path.join(DATA, name)
    if not os.path.exists(p):
        return None
    try:
        with open(p, encoding='utf-8') as f:
            return json.load(f)
    except ValueError as e:
        warnung(f'{name} ist kein gültiges JSON und wurde ausgelassen: {e}')
        return None


NON_BLOQUANT = {'', 'aucun', 'aucune', 'non', 'rien', '-', 'n/a', 'nc', 'n/d', 'sans',
                'kein', 'keine', 'keiner', 'nein', 'nichts', 'ohne', 'k. a.', 'k.a.'}


def bloquant(v):
    """Eine fehlende Zulieferung, kein aus Höflichkeit ausgefülltes Feld."""
    return (v or '').strip().lower() not in NON_BLOQUANT


def tierce(v):
    """Drittquelle / tierce partie / third party."""
    v = (v or '').lower()
    return any(m in v for m in ('dritt', 'tier', 'third'))


entity = read_json('entity.json')
queries = read_csv('queries.csv', 'query', 'intention', 'priorite')
pages = read_csv('pages.csv', 'titre', 'type', 'priorite')
proof = read_csv('proof.csv', 'affirmation', 'type', 'confiance')
authority = read_csv('authority.csv', 'cible', 'type')
assets = read_csv('data_assets.csv', 'nom', 'question')
visib = read_csv('visibility.csv', 'query', 'moteur', 'mentionnee', 'citee')

C = dict(
    bg='#fbf9f4', panel='#ffffff', line='rgba(16,20,34,.09)', txt='#101422',
    muted='#5c667e', faint='#8b93a7', accent='#1B3E8F', accent2='#4685F0',
    warn='#b45309', bad='#be123c', good='#1f7a4d',
)

PRIO = {'P0': C['bad'], 'P1': C['accent'], 'P2': C['faint'],
        'P3': C['faint']}
CONF = {'haute': C['good'], 'high': C['good'], 'moyenne': C['warn'],
        'medium': C['warn'], 'faible': C['bad'], 'basse': C['bad'], 'low': C['bad'],
        'hoch': C['good'], 'mittel': C['warn'], 'niedrig': C['bad'], 'gering': C['bad']}


def chip(txt, color):
    return (f'<span class="chip" style="color:{color};border-color:{color}33;'
            f'background:{color}12">{esc(txt)}</span>')


def missing(what, how):
    return (f'<div class="empty"><strong>{esc(what)}: nicht erhoben.</strong>'
            f'<div>{esc(how)}</div></div>')


def yesno(v):
    z = zaehlwert(v)
    if z:
        k, n = z
        if n < 30:
            return f'{k} von {n}'
        u, o = wilson(k, n)
        return (f'{k} von {n}<div class="muted">{k / n * 100:.0f} % '
                f'({u * 100:.0f}–{o * 100:.0f} %)</div>')
    j = ja_nein(v)
    if j is None:
        return '<span class="muted">k. A.</span>'
    return f'<span class="dot {"ok" if j else "no"}"></span>{"ja" if j else "nein"}'


BESTAETIGT = {'bestätigt', 'verifiziert', 'belegt', 'geprüft', 'nachweis verfügbar',
              'vérifié', 'prouvé', 'verified', 'ok'}


def status_farbe(st):
    """Grün nur bei ausdrücklicher Bestätigung; Unbekanntes bleibt neutral."""
    s = st.strip(' []').lower()
    if s in BESTAETIGT:
        return C['good']
    if any(m in s for m in ('nicht', 'erstellen', 'beschaffen', 'non ', 'produire')):
        return C['bad']
    if any(m in s for m in ('zu prüfen', 'à vérifier', 'offen', 'hypothese')):
        return C['warn']
    return C['faint']


# ---------- Zusammenfassung ----------
def count_by(rows, key):
    out = {}
    for r in rows or []:
        k = (r.get(key) or '').strip() or 'k. A.'
        out[k] = out.get(k, 0) + 1
    return out


kpis = []
if queries is not None:
    byp = count_by(queries, 'priorite')
    kpis.append(('Anfragen', len(queries),
                 ' · '.join(f'{k} {v}' for k, v in sorted(byp.items()))))
else:
    kpis.append(('Anfragen', 'k. A.', 'queries.csv fehlt'))

if pages is not None:
    bloq = sum(1 for r in pages if bloquant(r.get('bloque_par')))
    kpis.append(('Seiten im Portfolio', len(pages),
                 f'{bloq} durch fehlende Zulieferung des Kunden blockiert' if bloq else 'keine blockierende Zulieferung'))
else:
    kpis.append(('Seiten im Portfolio', 'k. A.', 'pages.csv fehlt'))

if proof is not None:
    third = sum(1 for r in proof if tierce(r.get('type')))
    weak = sum(1 for r in proof if (r.get('confiance') or '').strip().lower()
               in ('niedrig', 'gering', 'faible', 'basse', 'low'))
    kpis.append(('Erfasste Aussagen', len(proof),
                 f'{third} durch Drittquelle gestützt · {weak} mit niedrigem Vertrauen'))
else:
    kpis.append(('Erfasste Aussagen', 'k. A.', 'proof.csv fehlt'))

if visib is not None and visib:
    gez = [r for r in visib if zaehlwert(r.get('mentionnee')) or zaehlwert(r.get('citee'))]
    if gez:
        def summe(key):
            z = [x for x in (zaehlwert(r.get(key)) for r in gez) if x]
            return f'{sum(k for k, _ in z)} von {sum(n for _, n in z)}' if z else 'k. A.'
        rest = len(visib) - len(gez)
        kpis.append(('Anfragen je Suchmaschine erhoben', len(visib),
                     f'{summe("mentionnee")} Antworten mit Erwähnung · {summe("citee")} mit Zitat'
                     + (f' · {rest} Zeilen ohne Zählwerte' if rest else '')))
    else:
        tot = len(visib)
        men = sum(ja_nein(r.get('mentionnee')) is True for r in visib)
        cit = sum(ja_nein(r.get('citee')) is True for r in visib)
        kpis.append(('Erhebungen zur KI-Sichtbarkeit', tot,
                     f'{men}/{tot} erwähnt · {cit}/{tot} als Quelle zitiert'))
else:
    kpis.append(('Erhebungen zur KI-Sichtbarkeit', 'k. A.',
                 'keine Erhebung zur KI-Sichtbarkeit'))


kpi_html = ''.join(
    f'<div class="kpi"><div class="kn">{esc(v)}</div><div class="kl">{esc(l)}</div>'
    f'<div class="ks">{esc(s)}</div></div>' for l, v, s in kpis)

# Entität
if entity:
    def field(label, key):
        v = entity.get(key)
        if isinstance(v, list):
            v = ' · '.join(str(x) for x in v)
        if not v:
            return ''
        return (f'<div class="frow"><div class="fk">{esc(label)}</div>'
                f'<div class="fv">{esc(v)}</div></div>')
    ent_rows = ''.join([
        field('Marke', 'marque'), field('Produkt', 'produit'),
        field('Kategorie', 'categorie'), field('ICP', 'icp'),
        field('Markt', 'marche'), field('Sprachen', 'langues'),
    ])
    diffs = entity.get('differenciateurs') or []
    dh = ''
    if diffs:
        dh = '<table class="t"><thead><tr><th>Alleinstellungsmerkmal</th><th>Nachweis</th><th>Status</th></tr></thead><tbody>'
        for d in diffs:
            st = (d.get('statut') or '').strip()
            col = status_farbe(st)
            dh += (f'<tr><td>{esc(d.get("claim"))}</td><td class="muted">{esc(d.get("preuve"))}</td>'
                   f'<td>{chip(st or "k. A.", col)}</td></tr>')
        dh += '</tbody></table>'
    lim = entity.get('limites') or []
    lh = ('<ul class="ul">' + ''.join(f'<li>{esc(x)}</li>' for x in lim) + '</ul>') if lim else ''
    entity_html = (f'<div class="card"><h3>Entität</h3><div class="fields">{ent_rows}</div></div>'
                   + (f'<div class="card"><h3>Alleinstellungsmerkmale und Nachweise</h3>{dh}</div>' if dh else '')
                   + (f'<div class="card"><h3>Offen benannte Grenzen</h3>{lh}</div>' if lh else ''))
else:
    entity_html = missing('Entitätskarte', 'data/entity.json ausfüllen (Schritt 1).')


def table(rows, cols, cellfn=None, searchkeys=None, filters=None):
    """cols: [(Schlüssel, Beschriftung)]; cellfn(Schlüssel, Wert, Zeile) -> HTML oder None."""
    if rows is None:
        return None
    head = ''.join(f'<th>{esc(l)}</th>' for _, l in cols)
    body = []
    for r in rows:
        tds = []
        for k, _ in cols:
            v = (r.get(k) or '').strip()
            cell = cellfn(k, v, r) if cellfn else None
            dash = '<span class="muted">k. A.</span>'
            tds.append('<td>' + (cell if cell is not None else (esc(v) or dash)) + '</td>')
        blob = ' '.join((r.get(k) or '') for k in (searchkeys or [c for c, _ in cols])).lower()
        attrs = ''.join(f' data-{f}="{esc((r.get(f) or "").strip().lower())}"' for f in (filters or []))
        body.append(f'<tr data-s="{esc(blob)}"{attrs}>' + ''.join(tds) + '</tr>')
    return (f'<table class="t"><thead><tr>{head}</tr></thead><tbody>'
            + ''.join(body) + '</tbody></table>')


def qcell(k, v, r):
    if k == 'priorite':
        return chip(v or 'k. A.', PRIO.get(v.upper(), C['faint']))
    return None


q_html = table(queries,
               [('query', 'Anfrage'), ('intention', 'Intention'), ('priorite', 'Priorität'),
                ('chemin_citation', 'Zitationsweg'),
                ('type_page', 'Modul'), ('cluster', 'Cluster')],
               qcell, ['query', 'intention', 'cluster', 'type_page'],
               ['priorite', 'intention']) or missing(
    'Anfrage-Universum', 'data/queries.csv erstellen (Schritt 3).')


def pcell(k, v, r):
    if k == 'priorite':
        return chip(v or 'k. A.', PRIO.get(v.upper(), C['faint']))
    if k == 'bloque_par':
        return chip(v, C['warn']) if bloquant(v) else f'<span class="muted">{esc(v) or "keine"}</span>'
    if k in ('impact', 'effort') and v:
        return f'<span class="bn">{esc(v)}</span>'
    return None


p_html = table(pages,
               [('titre', 'Seite'), ('type', 'Modul'), ('cluster', 'Cluster'),
                ('requete_cible', 'Zielanfrage'), ('priorite', 'Priorität'),
                ('impact', 'Wirkung'), ('effort', 'Aufwand'),
                ('preuves_requises', 'Erforderlicher Nachweis'), ('bloque_par', 'Blockiert durch'),
                ('statut', 'Status')],
               pcell, ['titre', 'type', 'cluster', 'requete_cible', 'statut'],
               ['priorite', 'type', 'statut']) or missing(
    'Inhaltsportfolio', 'data/pages.csv erstellen (Schritt 5).')


def prcell(k, v, r):
    if k == 'confiance':
        return chip(v or 'k. A.', CONF.get(v.lower(), C['faint']))
    if k == 'type':
        col = C['accent'] if tierce(v) else C['faint']
        return chip(v or 'k. A.', col)
    if k == 'source' and (r.get('url_source') or '').strip():
        return f'<a href="{esc(r["url_source"])}" target="_blank" rel="noopener">{esc(v or r["url_source"])}</a>'
    return None


pr_html = table(proof,
                [('affirmation', 'Aussage'), ('page', 'Seite'), ('source', 'Quelle'),
                 ('type', 'Typ'), ('confiance', 'Vertrauen'), ('risque', 'Risiko'),
                 ('action', 'Maßnahme')],
                prcell, ['affirmation', 'page', 'source', 'action'],
                ['confiance', 'type']) or missing(
    'Proof Map', 'data/proof.csv erstellen (Schritt 6).')

a_html = table(authority,
               [('cible', 'Ziel'), ('type', 'Typ'), ('pourquoi', 'Warum es relevant ist'),
                ('sujet', 'Thema'), ('preuve_a_fournir', 'Zu liefernder Nachweis'),
                ('angle', 'Ansatz'), ('statut', 'Status')],
               None, ['cible', 'type', 'sujet', 'angle'], ['type', 'statut']) or missing(
    'Plan für Autorität durch Dritte', 'data/authority.csv erstellen (Schritt 8).')

as_html = table(assets,
                [('nom', 'Asset'), ('question', 'Beantwortete Frage'),
                 ('dataset', 'Datensatz'), ('methodologie', 'Methodik'),
                 ('frequence', 'Intervall'), ('angle_presse', 'Presseansatz'),
                 ('statut', 'Status')], None, None, ['statut'])
auth_html = a_html + ('<h3 class="sec">Daten-Assets</h3>' + as_html if as_html else '')


def vcell(k, v, r):
    if k in ('mentionnee', 'recommandee', 'citee'):
        return yesno(v)
    if k == 'runs' and v:
        try:
            n = int(v)
        except ValueError:
            return None
        return chip(v, C['good'] if n >= 30 else C['warn'])
    return None


v_html = table(visib,
               [('query', 'Anfrage'), ('moteur', 'Suchmaschine'), ('mode', 'Weg'), ('mentionnee', 'Erwähnt'),
                ('recommandee', 'Empfohlen'), ('citee', 'Als Quelle zitiert'),
                ('position', 'Position'), ('sources_citees', 'Zitierte Quellen'),
                ('acteurs_cites', 'Genannte Namen'), ('runs', 'Gültige Antworten'), ('date', 'Datum')],
               vcell, ['query', 'moteur', 'sources_citees'], ['moteur']) or missing(
    'Sichtbarkeit in KI-Antworten',
    'Keine Erhebung. Bogen mit scripts/erhebung.py anlegen, Aufwand vorab freigeben lassen. '
    'Solange keine Erhebung vorliegt, darf keine Sichtbarkeitszahl genannt werden.')

if visib:
    panel = ''
    for m, mode in dict.fromkeys(((r.get('moteur') or '').strip(), (r.get('mode') or '').strip())
                                 for r in visib):
        teil = [r for r in visib if ((r.get('moteur') or '').strip(),
                                     (r.get('mode') or '').strip()) == (m, mode)]
        if any(zaehlwert(r.get(k)) for r in teil for k in ('mentionnee', 'recommandee', 'citee')):
            panel += (f'<tr><td>{esc(m)}{esc(" (" + mode + ")") if mode else ""}</td><td>{len(teil)}</td>'
                      + ''.join(f'<td>{esc(anteil([r.get(k) for r in teil]))}</td>'
                                for k in ('mentionnee', 'recommandee', 'citee')) + '</tr>')
    if panel:
        panel = ('<h3 class="sec">Quote über das Panel</h3><table class="t"><thead><tr>'
                 '<th>Suchmaschine</th><th>Anfragen</th><th>Erwähnt</th><th>Empfohlen</th>'
                 '<th>Als Quelle zitiert</th></tr></thead><tbody>' + panel + '</tbody></table>'
                 '<h3 class="sec">Je Anfrage</h3>')
    v_html = ('<div class="note">Eine Quote für eine einzelne Anfrage wird erst ab 30 gültigen '
              'Antworten je Suchmaschine ausgewiesen. Werte darunter sind Beobachtungen und zählen '
              'nur für die Quote über das Panel. Intervalle: 95 %, nur Zufallsstreuung der Antworten.'
              '</div>' + panel + v_html)

TABS = [('synthese', 'Zusammenfassung', entity_html),
        ('requetes', 'Anfragen', q_html),
        ('pages', 'Seiten', p_html),
        ('preuves', 'Nachweise', pr_html),
        ('autorite', 'Autorität', auth_html),
        ('visibilite', 'KI-Sichtbarkeit', v_html)]

tabs_nav = ''.join(
    f'<button class="tab{" active" if i == 0 else ""}" data-t="{t}">{esc(l)}</button>'
    for i, (t, l, _) in enumerate(TABS))
tabs_body = ''.join(
    f'<section class="pane{" active" if i == 0 else ""}" id="p-{t}">{c}</section>'
    for i, (t, l, c) in enumerate(TABS))

HTML = f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>GEO-Strategie · {esc(BRAND)}</title>
<style>
*{{box-sizing:border-box}}
body{{margin:0;background:{C['bg']};color:{C['txt']};
 font:15px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
 -webkit-font-smoothing:antialiased}}
.wrap{{max-width:1360px;margin:0 auto;padding:0 28px 80px}}
header{{padding:52px 0 26px}}
h1{{font-size:34px;letter-spacing:-.02em;margin:0 0 6px;font-weight:600}}
.sub{{color:{C['muted']};font-size:14px}}
.mono{{font-family:ui-monospace,Consolas,monospace;font-size:12px;color:{C['faint']}}}
.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px;margin:22px 0 30px}}
.kpi{{background:{C['panel']};border:1px solid {C['line']};border-radius:14px;padding:18px 18px 16px}}
.kn{{font-size:30px;font-weight:600;letter-spacing:-.02em;line-height:1}}
.kl{{font-size:13px;font-weight:500;margin-top:8px}}
.ks{{font-size:12px;color:{C['muted']};margin-top:4px}}
nav{{display:flex;gap:4px;flex-wrap:wrap;border-bottom:1px solid {C['line']};margin-bottom:22px}}
.tab{{appearance:none;background:none;border:0;border-bottom:2px solid transparent;
 padding:11px 15px;font:500 14px system-ui,sans-serif;color:{C['muted']};cursor:pointer}}
.tab:hover{{color:{C['txt']}}}
.tab.active{{color:{C['accent']};border-bottom-color:{C['accent']}}}
.pane{{display:none}} .pane.active{{display:block}}
.toolbar{{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:16px}}
input.q{{flex:1;min-width:240px;padding:10px 14px;border:1px solid {C['line']};border-radius:10px;
 background:{C['panel']};font:14px system-ui,sans-serif;color:{C['txt']}}}
input.q:focus{{outline:none;border-color:{C['accent2']};box-shadow:0 0 0 3px {C['accent2']}1f}}
.fbtn{{appearance:none;background:{C['panel']};border:1px solid {C['line']};border-radius:999px;
 padding:8px 14px;font:500 13px system-ui,sans-serif;color:{C['muted']};cursor:pointer}}
.fbtn.active{{background:{C['accent']};border-color:{C['accent']};color:#fff}}
table.t{{width:100%;border-collapse:separate;border-spacing:0;background:{C['panel']};
 border:1px solid {C['line']};border-radius:14px;overflow:hidden;font-size:13.5px}}
.tw{{overflow-x:auto}}
th{{text-align:left;font-weight:500;font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;
 color:{C['faint']};padding:12px 14px;background:#f6f7fa;border-bottom:1px solid {C['line']};white-space:nowrap}}
td{{padding:12px 14px;border-bottom:1px solid {C['line']};vertical-align:top}}
tr:last-child td{{border-bottom:0}}
tbody tr:hover{{background:{C['accent2']}0a}}
.muted{{color:{C['faint']}}}
a{{color:{C['accent']}}}
.chip{{display:inline-block;border:1px solid;border-radius:999px;padding:2px 9px;
 font:500 12px system-ui,sans-serif;white-space:nowrap}}
.bar{{display:inline-block;width:52px;height:6px;border-radius:3px;background:{C['line']};
 vertical-align:middle;margin-right:7px;overflow:hidden}}
.bar i{{display:block;height:100%}}
.bn{{font-family:ui-monospace,Consolas,monospace;font-size:12px;color:{C['muted']}}}
.dot{{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:6px}}
.dot.ok{{background:{C['good']}}} .dot.no{{background:{C['bad']}}}
.card{{background:{C['panel']};border:1px solid {C['line']};border-radius:14px;padding:20px 22px;margin-bottom:16px}}
.card h3{{margin:0 0 14px;font-size:15px;font-weight:600}}
.fields{{display:grid;gap:2px}}
.frow{{display:grid;grid-template-columns:180px 1fr;gap:14px;padding:7px 0;border-bottom:1px solid {C['line']}}}
.frow:last-child{{border-bottom:0}}
.fk{{color:{C['faint']};font-size:13px}}
.ul{{margin:0;padding-left:18px;color:{C['muted']};font-size:14px}}
.ul li{{margin:4px 0}}
.empty{{background:{C['panel']};border:1px dashed {C['line']};border-radius:14px;padding:26px;
 color:{C['muted']};font-size:14px}}
.empty strong{{color:{C['txt']};display:block;margin-bottom:6px}}
.note{{background:#fff8ec;border:1px solid #f0dfc0;border-radius:12px;padding:12px 16px;
 font-size:13px;color:{C['warn']};margin-bottom:14px}}
.sec{{font-size:15px;font-weight:600;margin:30px 0 12px}}
footer{{margin-top:44px;padding-top:18px;border-top:1px solid {C['line']};
 color:{C['faint']};font-size:12px}}
@media(max-width:720px){{.frow{{grid-template-columns:1fr}} .wrap{{padding:0 16px 60px}}}}
</style></head><body>
<div class="wrap">
<header>
  <h1>GEO-Strategie · {esc(BRAND)}</h1>
  <div class="sub">Anfrage-Universum, Inhaltsportfolio, Nachweise, Autorität durch Dritte und Sichtbarkeit in generierten Antworten.</div>
  <div class="mono">Erstellt am {date.today().strftime('%d.%m.%Y')}</div>
</header>
<div class="kpis">{kpi_html}</div>
<nav>{tabs_nav}</nav>
<div class="toolbar"><input class="q" type="search" placeholder="In der angezeigten Tabelle suchen…"></div>
{tabs_body}
<footer>Leere Felder sind fehlende Erhebungen, keine Nullwerte. Ohne reale Erhebung wird keine Sichtbarkeitszahl angezeigt.</footer>
</div>
<script>
const panes=[...document.querySelectorAll('.pane')];
document.querySelectorAll('.tab').forEach(b=>b.onclick=()=>{{
  document.querySelectorAll('.tab').forEach(x=>x.classList.remove('active'));
  b.classList.add('active');
  panes.forEach(p=>p.classList.toggle('active',p.id==='p-'+b.dataset.t));
  document.querySelector('input.q').value='';filter();toolbar();
}});
function toolbar(){{
  const pane=document.querySelector('.pane.active');
  document.querySelector('.toolbar').style.display=
    (pane&&pane.querySelector('table.t'))?'flex':'none';
}}
function filter(){{
  const q=document.querySelector('input.q').value.trim().toLowerCase();
  const pane=document.querySelector('.pane.active');
  if(!pane)return;
  pane.querySelectorAll('tbody tr').forEach(tr=>{{
    tr.style.display=(!q||(tr.dataset.s||'').includes(q))?'':'none';
  }});
}}
document.querySelector('input.q').addEventListener('input',filter);
toolbar();
document.querySelectorAll('table.t').forEach(t=>{{
  const w=document.createElement('div');w.className='tw';
  t.parentNode.insertBefore(w,t);w.appendChild(t);
}});
</script>
</body></html>"""

os.makedirs(ROOT, exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(HTML)

present = [n for n, v in [('entity.json', entity), ('queries.csv', queries), ('pages.csv', pages),
                          ('proof.csv', proof), ('authority.csv', authority),
                          ('data_assets.csv', assets), ('visibility.csv', visib)] if v]
absent = [n for n, v in [('entity.json', entity), ('queries.csv', queries), ('pages.csv', pages),
                         ('proof.csv', proof), ('authority.csv', authority),
                         ('data_assets.csv', assets), ('visibility.csv', visib)] if not v]
print(f'Dashboard geschrieben: {OUT}')
print(f'  vorhanden: {", ".join(present) or "keine"}')
if absent:
    print(f'  fehlend (als nicht erhoben angezeigt): {", ".join(absent)}')

