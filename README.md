# Claude-Code-Skill: GEO-Strategie

Erstellt eine Akquisitionsstrategie für SEO × GEO, um in Google, ChatGPT, Gemini und Perplexity zitiert und empfohlen zu werden.

Der Skill geht von den Angeboten des Unternehmens und den Fragen seiner Käufer aus, nicht vom Suchvolumen. Er liefert eine Strategie in 10 Schritten, eine 90-Tage-Roadmap und 10 priorisierte Maßnahmen.

Erstellt von Timothée Boussardon, Berater für SEO und GEO: [organikk.co](https://organikk.co). Deutsche, inhaltlich überarbeitete Fassung des [französischen Originals](https://github.com/timboussardon-sketch/skill-strategie-geo).

## Installation

```bash
git clone https://github.com/sartorisdatenschutz/skill-strategie-geo.git
cp -R skill-strategie-geo/strategie-geo ~/.claude/skills/
```

Danach in Claude Code: „GEO-Strategie für [Website]“.

## Inhalt

| Datei | Funktion |
|---|---|
| `strategie-geo/SKILL.md` | Die 10 Schritte, das Format des Ergebnisses in 13 Teilen, die Regeln |
| `strategie-geo/references/` | Chancenregister, Anfrage-Universum, Nachweise und Entitäten, Messung, Seitenvorlagen, Portfolios |
| `strategie-geo/scripts/erhebung.py` | Erhebungsbogen für KI-Antworten anlegen und auswerten, ohne automatische Abfrage |
| `strategie-geo/scripts/build_dashboard.py` | Offline-Dashboard in HTML auf Basis der CSV-Dateien im Ordner `data/` |

Erhebung und Dashboard:

```bash
python3 strategie-geo/scripts/erhebung.py plan <projektordner> --stufe 1
python3 strategie-geo/scripts/erhebung.py auswerten <projektordner>
python3 strategie-geo/scripts/build_dashboard.py <projektordner> "Name der Marke"
```
