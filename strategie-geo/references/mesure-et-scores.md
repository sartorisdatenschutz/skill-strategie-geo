# Geschäftliche Messung und Panel — Definitionen

Die geschäftliche Auswahl richtet sich nach `chancenregister.md`. Die folgenden Bewertungsschemata für Inhalte sind niemals Scores für geschäftliche Priorität. Ein Zitat zeigt an, dass eine URL in der Antwort vorkommt, nicht dass die Seite vollständig gelesen wurde, und auch keinen Verkauf.

Erwähnungs-/Zitat-/Empfehlungsquote: positive Antworten geteilt durch gültige, für dieses Kriterium bewertete Antworten, je Frage und Suchmaschine. Unbekanntes, Fehler und fehlende Durchläufe bleiben sichtbar. Share of Voice: Paare Marke–Antwort / Paare Akteur–Antwort für die beobachteten Akteure, bezogen auf Antworten, in denen alle bewertet wurden. Immer Zeitraum, Panel, Suchmaschine, Modus, Wiederholungen, Quelle und Nenner angeben; niemals „Marktanteil“. Berechnet wird aus den einzelnen Durchläufen in `data/erhebungen.csv`, nicht aus einer Zählung aggregierter Zeilen.

Google-Nachfrage, Kundenfragen und KI-Beobachtungen bleiben getrennt. Wiederholte Durchläufe verringern nur die Zufallsstreuung der Antworten. Sie belegen nicht, dass das Panel für die Käufer repräsentativ ist. Diese Einschränkung immer ausweisen. Kein Übergang Sichtbarkeit → Traffic → Umsatz ohne dokumentierte Daten. Kostenpflichtige Abfragen erst nach Kostenfreigabe starten.

# Bewertungsschemata und Messung

## 1. Content Engineering Score, von 100

Eine Seite wird vor der Veröffentlichung bewertet. Unter 70 wird sie nicht veröffentlicht.

| Kriterium | Punkte | Was bewertet wird |
|---|---|---|
| Intent Match | 20 | beantwortet die Seite die angestrebte Anfrage wirklich, und zwar für sich allein |
| Information Quality | 15 | sind die Informationen richtig, genau und aktuell |
| Extraction Clarity | 15 | kann eine Suchmaschine die Antwort herauslösen, ohne die ganze Seite zu lesen |
| Evidence | 15 | sind die wichtigen Aussagen mit Quellen belegt |
| Entity Coverage | 10 | stärkt die Seite Beziehungen im Entitätsgraphen |
| Differentiation | 10 | liefert sie eine Information, die andere Seiten zum Thema nicht haben |
| Internal Connectivity | 5 | ist sie mit der Pillar-Seite und den Nachbarseiten des Clusters verknüpft |
| Freshness | 5 | trägt sie ein Aktualisierungsdatum, und wird es gepflegt |
| Third-party potential | 5 | hätte eine andere Quelle einen Grund, sie zu zitieren |

Deutung niedriger Werte:

- Intent Match unter 12: Die Seite behandelt ein Thema, keine Frage. In der Gliederung neu ansetzen.
- Extraction Clarity unter 9: Die Antwort geht unter. Die direkte Antwort an den Anfang stellen.
- Evidence unter 9: Die Seite behauptet. Vor der Veröffentlichung die Proof Gap Analysis durchlaufen.
- Differentiation unter 5: Jede Suchmaschine hätte diese Seite schreiben können. Sie hat keine Daseinsberechtigung.

Zu jedem Kriterium die Punktzahl mit einem Satz und einer Textstelle der Seite begründen. Ohne Begründung zählt die Bewertung nicht.

## 2. Kannibalisierungsprüfung

Vier Überschneidungssignale abgleichen: identische Intention, identische Entitäten, ähnliche Formulierung, sich überlappende Anfragen.

| Entscheidung | Wann |
|---|---|
| BEHALTEN | die Intentionen sind verschieden, die Überschneidung ist oberflächlich |
| ZUSAMMENFÜHREN | zwei Seiten beantworten dieselbe Frage, keine ist vollständig |
| WEITERLEITEN | eine Seite ist redundant und die andere in jeder Hinsicht besser |
| NEU POSITIONIEREN | die Seite hat einen eigenen Wert, zielt aber auf die falsche Anfrage |
| LÖSCHEN | die Seite hat weder Anfrage noch Nachweis noch eingehenden Link |

Umgang mit der alten URL:

| Fall | Antwort des Servers |
|---|---|
| Es gibt eine gleichwertige Ersatzseite | 301 auf genau diese Seite |
| Es gibt keinen inhaltlich passenden Ersatz | 404 oder 410 |

Nicht ersatzweise auf die Startseite oder eine nur entfernt verwandte Seite weiterleiten: Google behandelt das als Soft 404. Vor dem Löschen prüfen, ob die Seite noch Zugriffe, Conversions oder externe Links hat. Interne Links und Sitemap danach bereinigen.

Daten für die Prüfung: in der Search Console je Anfrage die Seiten anzeigen lassen. Erscheinen für dieselbe Anfrage mehrere URLs im Wechsel, deren Suchergebnisse und Intention vergleichen, bevor entschieden wird.

## 3. AI Visibility, die sieben Messgrößen

Niemals als einzelner Gesamtscore dargestellt. Jede beantwortet eine andere Frage.

| Messgröße | Definition | Was sie aussagt |
|---|---|---|
| Erwähnungsquote | Anteil der Antworten, in denen der Name vorkommt | existiert die Entität für die Suchmaschine |
| Zitatquote | Anteil der Antworten, in denen die Domain als Quelle zitiert wird | werden die Seiten gelesen und übernommen |
| Empfehlungsquote | Anteil der Antworten, in denen die Entität als Lösung vorgeschlagen wird | empfiehlt die Suchmaschine sie, statt sie nur zu nennen |
| Durchschnittliche Position | Rang des Namens in der vorgeschlagenen Liste | ist sie erste Wahl oder eine Nennung am Ende |
| Share of Voice | Anteil der Marke an allen genannten Namen | welchen Platz sie in der Kategorie einnimmt |
| Quellenvielfalt | Anzahl verschiedener zitierter Domains je Antwort | stützt sich die Antwort auf ein Ökosystem oder auf eine einzige Seite |
| Drittzitatquote | Anteil der Zitate, die von einer anderen Domain als der eigenen Website stammen | ist die Autorität erworben oder nur behauptet |

## 4. Die Erhebung je Anfrage

### Zwei Stufen

Die volle Zahl an Durchläufen für jede Frage ist weder bezahlbar noch nötig. Deshalb:

| Stufe | Umfang | Durchläufe | Zulässige Aussage |
|---|---|---|---|
| 1. Panel | bis zu 50 Fragen | 5 je Frage und Suchmaschine | Quote über das gesamte Panel je Suchmaschine; genannte Namen und Quellen; Hinweise auf Lücken |
| 2. Kernfragen | höchstens 10 Fragen mit geschäftlicher Priorität | 30 je Frage und Suchmaschine | Quote je einzelner Frage |

Bei drei Suchmaschinen sind das höchstens 50 × 3 × 5 = 750 und 10 × 3 × 30 = 900 Abfragen. Stufe 2 nur durchführen, wenn eine Entscheidung von der Quote einer einzelnen Frage abhängt. Reicht das Budget nicht, zuerst Fragen streichen, nicht Durchläufe.

### Unsicherheit

Jede Quote mit Zähler, Nenner und 95-%-Intervall angeben. Anhaltswerte bei einer beobachteten Quote von 50 %:

| Gültige Antworten | Intervall |
|---|---|
| 5 | 12–77 % (bei 2 von 5) |
| 10 | 24–76 % |
| 30 | 33–67 % |
| 100 | 40–60 % |
| 250 | 44–56 % |

Bei 30 Durchläufen je Zeitpunkt ist ein Unterschied unter rund 25 Prozentpunkten nicht vom Zufall zu unterscheiden. Solche Veränderungen nicht als Erfolg oder Rückgang darstellen. Das Intervall setzt voneinander unabhängige Durchläufe voraus: jede Abfrage in einer neuen Sitzung, ohne Gedächtnis und ohne Personalisierung.

### Durchführung

1. `python3 scripts/erhebung.py plan <projektordner> --stufe 1` legt `data/erhebungen.csv` aus `data/queries.csv` an und nennt die Zahl der Abfragen. Für Stufe 2 `--stufe 2` verwenden; ausgewählt werden die P0-Anfragen, höchstens zehn.
2. Aufwand und Kosten freigeben lassen.
3. Je Durchlauf eine Zeile ausfüllen: `valide`, `mentionnee`, `recommandee`, `citee` mit ja oder nein, dazu Position, Quellen und genannte Namen. Nicht Bewertbares leer lassen, fehlgeschlagene Abfragen mit `valide` = nein kennzeichnen. In Stufe 2 fehlgeschlagene Abfragen in einer zusätzlichen Zeile wiederholen, bis 30 gültige Antworten vorliegen.
4. `python3 scripts/erhebung.py auswerten <projektordner>` schreibt `data/visibility.csv` für das Dashboard.

Das Skript fragt selbst keine KI-Dienste ab. Die Antworten werden von Hand oder über eine offizielle API erhoben. API-Antworten können von denen der App abweichen: den Weg in der Spalte `mode` festhalten und beide nie mischen. Vor automatisierten Abfragen die Nutzungsbedingungen des Anbieters prüfen.

### Darstellung für den Kunden

Ein Block je Anfrage, je Suchmaschine, je Datum.

```
Anfrage: "bestes Tool für [Kategorie] in [Land]"
Suchmaschine: 
Datum: 
Gültige Antworten: 
Marke erwähnt: x von y (Intervall)
Empfohlen: x von y (Intervall)
Als Quelle zitiert: x von y (Intervall)
Position in der Antwort: #
Zitierte Quellen: 
Stattdessen genannte Namen: 
```

Zwei Messregeln:

- **Keine Quote für eine einzelne Frage unter 30 gültigen Antworten je Suchmaschine.** Darunter nur die Quote über das Panel angeben und die Einzelantworten als Beobachtung beschreiben.
- **Keine Sichtbarkeitszahl ohne reale Erhebung.** Ohne Erhebung beschreibt das Ergebnis das Protokoll und lässt die Felder leer. Es schätzt nicht.

Jede Erhebung verursacht kostenpflichtige Aufrufe: die Berechnung nennen (Anfragen × Suchmaschinen × Durchläufe) und vor dem Start die Freigabe abwarten.

## 5. Citation Engineering, die Maßnahmenschleife

Das nützlichste Ergebnis einer Erhebung ist nicht der Score, sondern die Spalten „stattdessen genannte Namen“ und „zitierte Quellen“.

```
Anfrage
 ↓ aktuelle Antwort
 ↓ genannte Namen
 ↓ zitierte Quellen
 ↓ warum diese Quellen zitiert wurden (Format, Aktualität, Nachweis, Autorität)
 ↓ fehlender Inhalt oder fehlender Nachweis
 ↓ Maßnahme: Seite, Nachweis oder Kontaktaufnahme mit Dritten
```

Die Liste der Domains, die anstelle der Marke zitiert werden, wird unmittelbar zur Zielliste des Plans für Autorität durch Dritte.

## 6. Taktung

| Zeitpunkt | Was getan wird |
|---|---|
| Vor der Produktion | Baseline: Stufe 1 für das Panel, bei Bedarf Stufe 2 für Kernfragen |
| Tag 30 | keine Quoten; prüfen, ob veröffentlichte Seiten indexiert sind und als Quelle auftauchen |
| Tag 90 | dieselben Stufen, Fragen und Suchmaschinen wie bei der Baseline, Vergleich mit Intervallen, Abwägung |
| Danach | halbjährlich Stufe 1; Stufe 2 nur vor einer Entscheidung, die davon abhängt |

Ohne Baseline ist keine spätere Erhebung interpretierbar. Sie ist die erste Ausgabe, die zu tätigen ist, noch vor der ersten Seite.
