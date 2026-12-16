# Geschäftliche Messung und Panel — gemeinsamer Vertrag

Für neue Aufträge legen `wiki/methodes/opportunites-business.md` und der zugehörige Rechner die operativen Definitionen fest. Die folgenden Bewertungsschemata für Inhalte sind niemals Scores für geschäftliche Priorität. Ein Zitat zeigt an, dass eine URL in der Antwort vorkommt, nicht dass die Seite vollständig gelesen wurde, und auch keinen Verkauf.

Erwähnungs-/Zitat-/Empfehlungsquote: positive Antworten geteilt durch gültige, für dieses Kriterium bewertete Antworten, je Frage und Suchmaschine. Unbekanntes, Fehler und fehlende Durchläufe bleiben sichtbar. Share of Voice: Paare Marke–Antwort / Paare Akteur–Antwort für die beobachteten Akteure, bezogen auf Antworten, in denen alle bewertet wurden. Immer Zeitraum, Panel, Suchmaschine, Modus, Wiederholungen, Quelle und Nenner angeben; niemals „Marktanteil“. Maßgeblich sind die Formeln des gemeinsamen Ergebnisses, nicht eine Zählung aggregierter CSV-Zeilen.

Google-Nachfrage, Kundenfragen und KI-Beobachtungen bleiben getrennt. Dreißig Erhebungen sind eine bestehende Erhebungsregel, kein statistischer Beleg für Repräsentativität. Bei diesem Protokoll die Einschränkung ausweisen. Kein Übergang Sichtbarkeit → Traffic → Umsatz ohne dokumentierte Daten. Kostenpflichtige Befehle behalten ihre Kostenfreigabe.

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

Für eine feine Bewertung der Zitiersignale die Seite an `seo-geo-audit` übergeben.

## 2. Kannibalisierungsprüfung

Vier Überschneidungssignale abgleichen: identische Intention, identische Entitäten, ähnliche Formulierung, sich überlappende Anfragen.

| Entscheidung | Wann |
|---|---|
| BEHALTEN | die Intentionen sind verschieden, die Überschneidung ist oberflächlich |
| ZUSAMMENFÜHREN | zwei Seiten beantworten dieselbe Frage, keine ist vollständig |
| WEITERLEITEN | eine Seite ist redundant und die andere in jeder Hinsicht besser |
| NEU POSITIONIEREN | die Seite hat einen eigenen Wert, zielt aber auf die falsche Anfrage |
| LÖSCHEN | die Seite hat weder Anfrage noch Nachweis noch eingehenden Link |

Eine Löschung erfolgt per 301-Weiterleitung auf die nächstliegende Seite. Niemals per 410.

Detaillierte Analyse: `seo-cannibalisation`.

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

Das ist die Form, die der Kunde liest. Ein Block je Anfrage, je Suchmaschine, je Datum.

```
Anfrage: "bestes Tool für [Kategorie] in [Land]"
Suchmaschine: 
Datum: 
Marke erwähnt: ja / nein
Empfohlen: ja / nein
Als Quelle zitiert: ja / nein
Position in der Antwort: #
Zitierte Quellen: 
Stattdessen genannte Namen: 
```

Zwei Messregeln:

- **Mindestens 30 Erhebungen je Anfrage und je Suchmaschine.** Die Streuung zwischen den generierten Antworten ist hoch. Unter 30 ausdrücklich vermerken: Das ist keine belastbare Stichprobe.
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
| Vor der Produktion | Baseline für die P1-Anfragen und eine Stichprobe der P2-Anfragen |
| Tag 30 | erste Kontrollerhebung, nur zu dem, was veröffentlicht wurde |
| Tag 90 | vollständige Erhebung, Vergleich mit der Baseline, Abwägung |
| Danach | vierteljährlich, zusätzlich eine Einzelerhebung nach jeder größeren Veröffentlichung |

Ohne Baseline ist keine spätere Erhebung interpretierbar. Sie ist die erste Ausgabe, die zu tätigen ist, noch vor der ersten Seite.
