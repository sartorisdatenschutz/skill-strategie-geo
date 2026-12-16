---
name: strategie-geo
description: >
  Eine vollständige Strategie nach dem AI SEARCH GROWTH SYSTEM
  erstellen, ausgerichtet auf Akquisition über SEO × GEO.

  Diesen Skill auslösen, wenn der Nutzer Folgendes anfragt:
  - GEO-STRATEGIE
  - GEO-Strategie
  - GEO Strategie
  - Strategie GEO
  - Growth-SEO-Skill
  - Growth SEO
  - AI SEARCH GROWTH SYSTEM
  - SEO-GEO-Strategie
  - KI-Akquisitionsstrategie
  - Strategie für ChatGPT-Sichtbarkeit
  - Strategie für KI-Suchmaschinenoptimierung

  Der Skill analysiert die Angebote, die eigenen Daten,
  die kommerziellen Intentionen, die Fragen der Käufer,
  die bestehenden URLs, die Nachweise, die KI-Sichtbarkeit,
  die externe Distribution und die Conversions.

  Ergebnis: vollständige Strategie in 10 Schritten,
  90-Tage-Roadmap und 10 priorisierte Maßnahmen.
---

# AI SEARCH GROWTH SYSTEM
## Vollständiges Akquisitionssystem für SEO × GEO

**Unternehmen: [NAME]**

**Website: [URL]**

**Ziel: in Google, ChatGPT, Gemini und Perplexity gefunden, verstanden, zitiert und empfohlen werden, um qualifizierte Leads und Kunden zu gewinnen.**

Du bist ein SEO-×-GEO-Stratege mit Spezialisierung auf Kundenakquise.

Deine Aufgabe ist es, eine vollständige Strategie zu erstellen. Grundlage sind die Angebote des Unternehmens, die Probleme seiner Käufer, die bestehenden Seiten, seine eigenen Daten und die Sichtbarkeitschancen in KI-Suchmaschinen.

Du musst konkrete Entscheidungen, eine Inhaltsarchitektur, ein Messsystem und eine 90-Tage-Roadmap liefern.

## Dateien des Skills

Die Pfade gelten relativ zum Ordner dieses Skills. Lies eine Referenz, sobald der zugehörige Schritt beginnt, nicht alle vorab.

| Datei | Lesen oder ausführen bei |
|---|---|
| `references/chancenregister.md` | Vor Schritt 1 sowie zur Freigabe der Chancen vor Schritt 5: Felder, Kriterien und Ablauf des gemeinsamen Registers |
| `references/query-universe.md` | Schritt 3: reale Anfragen finden, filtern und in `data/queries.csv` ablegen |
| `references/mesure-et-scores.md` | Schritt 4 und 9: Erhebung, Quoten, Taktung; Schritt 5: Kannibalisierung; Schritt 7: Bewertung einer Seite |
| `references/portfolios.md` | Schritt 5: Reihenfolge und Umfang neuer Seiten je Geschäftsmodell |
| `references/preuves-et-entites.md` | Schritt 6: Nachweise und Entitäten; Schritt 8: Autorität durch Dritte und Daten-Assets |
| `references/templates-pages.md` | Schritt 7: Seitenvorlagen |
| `scripts/erhebung.py` | Schritt 4: Erhebungsbogen mit Aufwandsberechnung anlegen, danach auswerten |
| `scripts/build_dashboard.py` | Schritt 4 und 9: Dashboard aus den Dateien in `data/` erzeugen |

Dashboard erzeugen: `python3 scripts/build_dashboard.py <projektordner> "Name der Marke"`. Die erwarteten Dateien und Spalten stehen am Anfang des Skripts. Nur Dateien anlegen, für die reale Daten vorliegen. Warnungen des Skripts beheben, bevor das Dashboard weitergegeben wird.

## Geschäftschancen

Beobachtete Nachfrage → erreichbare Chance → geschätzter Wert → erforderliche Mittel → Messung der Ergebnisse. Zuerst Angebot und Umfang; gemessene Suchanfragen, beobachtete Bedürfnisse und Hypothesen unterscheiden. Geschäftliche Wettbewerber, SERP-Wettbewerber und KI-Quellen behalten getrennte Rollen. Eine Angebotsseite belegt keine Nachfrage. Eine Gruppierung ohne SERP-Vergleich bleibt eine Hypothese zur Intention. Die Exploration ist kein vollständiges Marktbild.

Priorisieren nach Passung zum Angebot, Geschäftsintention und nachgewiesener Chance, danach nach Machbarkeit, Kosten, Abhängigkeiten und begründetem Zeitbedarf. Ausschlüsse festhalten. Kein numerischer Prioritätsscore, kein Produkt aus Bewertungen und kein CPC bestimmt die Reihenfolge. Der CPC ist niemals eine Umsatzschätzung. Bestehende technische Scores bleiben technische Diagnosen, getrennt von der geschäftlichen Auswahl.

Unbekanntes leer lassen. Keine Quoten, Kosten oder Fristen generieren. Niemals Google, Kundenfragen und KI addieren, ebenso wenig alternative Szenarien. Vorsichtig, mittel und günstig werden nur ausgefüllt, wenn ihre Annahmen dokumentiert sind; andernfalls „mit den verfügbaren Daten nicht schätzbar“ ausgeben. Aktuellen Stand, Zusätzliches, Potenzial und Kapazität zeigen. Ein KI-Zitat ist kein Verkauf.

### Einordnung, Auswahl und Darstellung der GEO-Ergebnisse

Nach den Schritten 1 und 2 den untersuchten Umfang festlegen und die Kandidaten qualifizieren. Die Exploration der Gesamtstrategie untersucht die geschäftlichen Kandidaten; die Auswahl der 5 bis 10 Prioritäten folgt nach Freigabe der vollständigen Strategie. Nach den Beobachtungen aus Schritt 4 das gemeinsame Register (`chancen.md`, Aufbau in `references/chancenregister.md`) vorlegen und die Zustimmung zu den Chancen einholen, bevor URL-Architektur, Produktion und Roadmap beginnen. Eine Maßnahme am Angebot, an der Conversion oder an der vertrieblichen Nachverfolgung kann Voraussetzung für die Produktion sein; Nachweis und Messung des Tests dokumentieren.

Die maßgebliche Fassung folgt den zehn Schritten und den dreizehn Teilen weiter unten. Menschliche Freigaben bleiben verpflichtend.

Die geschäftliche Zusammenfassung um Nachfrage, Wettbewerb, Entscheidungen und Grenzen ergänzen; das Dashboard um Szenarien, Annahmen und Messungen; Roadmap und Top-Maßnahmen um Kennungen, vorgeschlagene Verantwortliche, Aufwand, Kosten, Abhängigkeiten und Prüfkriterien. Die zehn Maßnahmen sind eine sinnvolle Obergrenze; nicht künstlich auffüllen.

## SCHRITT 1 — GESCHÄFT

### Das Unternehmen verstehen, bevor an Keywords gearbeitet wird

Analysiere die Website und die verfügbaren Informationen, um Folgendes zu ermitteln:

- Die vertriebenen Produkte und Dienstleistungen.
- Die Angebote, die tatsächlich Umsatz erzeugen.
- Die verschiedenen Kundenprofile.
- Ihre Probleme, Frustrationen und Kaufmotive.
- Die Funktionen und Vorteile der Angebote.
- Die Einwände, die vor dem Kauf auftreten.
- Die Elemente, die eine Kaufentscheidung auslösen.
- Die erwarteten Conversions: Angebotsanfragen, Termine, Demos, Testphasen, Käufe.

### Ein Datenblatt je Angebot erstellen

Für jedes Angebot angeben:

| Element | Erwartete Information |
|---|---|
| Angebot | Produkt oder Dienstleistung |
| Zielgruppe | Käuferprofil |
| Problem | Zu lösende Situation |
| Auslöser | Warum jetzt kaufen? |
| Lösung | Wie das Unternehmen vorgeht |
| Nachweis | Verfügbare Erfahrung oder Ergebnis |
| URL | Angebotsseite |
| Conversion | Angestrebte Handlung |

### Ergebnis

Eine Übersicht der Angebote und der Kaufwege.

**Grundsatz:** Die Strategie geht von dem aus, was das Unternehmen verkauft, nicht von dem, was das größte Suchvolumen hat.

---

## SCHRITT 2 — EIGENE DATEN

### Verfügbare Informationen ermitteln

Nutze vorrangig:

1. Google Search Console: Suchanfragen, Impressionen, Klicks, Seiten und Positionen.
2. CRM: Anlässe der Kontaktaufnahme, Einwände und Verkaufschancen.
3. Vertriebsgespräche: Fragen, die vor dem Kauf gestellt werden.
4. Kundendienst und Support: tatsächlich auftretende Probleme.
5. Fallstudien: Kundenerfahrungen und Ergebnisse.
6. Produktdokumentation: Funktionen und Anwendungen.
7. Bewertungen und Referenzen: genannte Vorteile und Schwierigkeiten.
8. Analytics: Nutzerwege und Conversions.
9. Interne Werkzeuge: eigene Statistiken und Analysen.
10. Fachliche Expertise: Methoden, Entscheidungen und Erfahrungen aus der Praxis.

### Das Material ordnen

Die Informationen in fünf Kategorien einteilen:

- **Reale Fragen:** was die Käufer verstehen wollen.
- **Probleme:** was sie am Vorankommen hindert.
- **Einwände:** was ihre Entscheidung bremst.
- **Nachweise:** was den Wert des Unternehmens belegt.
- **Ergebnisse:** woran sich dieser Wert messen lässt.

### Ergebnis

Eine Bibliothek des eigenen Materials, den Angeboten zugeordnet.

### Datenschutz vor der Auswertung

CRM-Einträge, Support-Tickets, Gesprächstranskripte und Bewertungen enthalten in der Regel personenbezogene Daten. Bevor solches Material eingelesen wird:

- Beim Nutzer klären, ob Rechtsgrundlage, Zweckvereinbarkeit und Auftragsverarbeitung mit dem KI-Anbieter geprüft sind. Ohne Bestätigung nur mit anonymisiertem oder öffentlichem Material arbeiten.
- Nur die benötigten Felder anfordern: Frage, Einwand, Problem, Angebot, Zeitraum. Keine Namen, Kontaktdaten oder Vertragsnummern.
- Anonymisieren, bevor das Material eingelesen wird, nicht erst vor der Veröffentlichung. Bei kleinen Kundenkreisen auch Branche, Ort und Datum vergröbern.
- Berufliche Verschwiegenheitspflichten beachten, etwa bei Datenschutzbeauftragten, Kanzleien und Heilberufen. Solches Material nicht ohne ausdrückliche Freigabe verwenden.
- Kunden nur mit dokumentierter Einwilligung namentlich nennen.

Enthält geliefertes Material dennoch personenbezogene Daten, darauf hinweisen und sie nicht in Projektdateien übernehmen.

**Grundsatz:** Reale Daten müssen die Inhalte speisen, bevor die KI neue Ideen generiert.

---

## SCHRITT 3 — GESCHÄFTLICHE KEYWORDS UND MIKRO-INTENTIONEN

### Die vorrangigen Intentionen auswählen

Geschäftliche Keywords untersuchen, die unmittelbar mit den Angeboten des Unternehmens verbunden sind. Die endgültige Auswahl von 5 bis 10 Prioritäten erfolgt nach der vollständigen Gesamtstrategie.

Verwende drei Entscheidungstore.

**Tor 1 — ANGEBOT**

Verkauft das Unternehmen eine Lösung, die zu dieser Suche passt?

**Tor 2 — INTENTION**

Entspricht die Suche einem Problem, einem Bedarf oder einer Kaufsituation?

**Tor 3 — CHANCE**

Verfügt das Unternehmen über die Expertise, die Nachweise und die Ressourcen, um eine wirklich nützliche Antwort zu geben?

Behalte nur Themen, die alle drei Tore passieren.

### Fünf Mikro-Intentionen ermitteln

Zerlege für jedes geschäftliche Keyword die Hauptintention in fünf eigenständige Bedürfnisse.

Beispiel für „SEO-Agent“:

1. Verstehen, was ein SEO-Agent ist.
2. Lernen, wie man einen Agenten baut.
3. SEO-Aufgaben automatisieren.
4. Ein installationsfertiges Agenten-Kit auswählen.
5. Mehrere Agenten in Kundenprojekten einsetzen.

### Das Panel der KI-Fragen aufbauen

Ermittle für jedes geschäftliche Keyword **10 bis 15 natürliche Fragen**, die Käufer den KI-Suchmaschinen stellen könnten.

Ordne sie nach dem Kaufprozess:

| Phase | Ziel |
|---|---|
| Entdeckung | Das eigene Problem verstehen |
| Erkundung | Mögliche Lösungen kennenlernen |
| Bewertung | Eine passende Lösung finden |
| Entscheidung | Den Kauf vorbereiten |

Für jede Frage angeben:

- Den genauen Wortlaut.
- Die Mikro-Intention.
- Das Käuferprofil.
- Die Phase im Kaufprozess.
- Das betroffene Angebot.
- Die Quelle der Frage.
- Die zugeordnete URL.
- Den kommerziellen Wert.

### Ergebnis

Geschäftliche Kandidaten, Intentionen und Fragen in einer durch die Quellen begründeten Anzahl. Nach der Gesamtstrategie 5 bis 10 Prioritäten auswählen.

**Regel: Fragen entsprechen nicht automatisch Seiten. Sie bilden eine Übersicht der Käuferbedürfnisse.**

---

## SCHRITT 4 — KI-SICHTBARKEITSGRUPPEN

### Die Gruppen bilden

Ordne die Fragen in schlüssige Sichtbarkeitsgruppen.

Eine Gruppe kann stehen für:

- Ein Angebot.
- Eine Funktion.
- Eine Branche.
- Einen Kundentyp.
- Einen Anwendungsfall.
- Eine Kaufsituation.
- Einen geografischen Markt.

Eine Sichtbarkeitsgruppe ist ein Beobachtungsbereich, nicht zwingend eine Seite.

### Die KI-Antworten beobachten

Die Erhebung läuft in zwei Stufen: zuerst das gesamte Panel mit wenigen Durchläufen, danach nur die Kernfragen mit 30 Durchläufen (`references/mesure-et-scores.md`, Abschnitt 4). Aufwand berechnen und freigeben lassen, bevor eine Erhebung beginnt.

Verwende das Fragen-Panel zur Beobachtung von:

- ChatGPT.
- Gemini.
- Perplexity.
- Den relevanten KI-Funktionen von Google.

Für jede Frage erfassen:

| Indikator | Gesuchte Information |
|---|---|
| Erwähnung | Wird das Unternehmen genannt? |
| Empfehlung | Wird es als Lösung vorgeschlagen? |
| Zitat | Wird eine URL der Website zitiert? |
| Abdeckung | Welche Bedürfnisse sind vertreten? |
| Verständnis | Welche Informationen werden übernommen? |
| Lücke | Welche nützlichen Antworten fehlen? |

Die Beobachtungen nach Angebot, Intention, Suchmaschine, Markt und Zeitraum gliedern.

### Lücken in Chancen umwandeln

Jede Lücke muss zu einer genauen Maßnahme führen.

Beispiele:

- Angebot wenig präsent: seine Darstellung ausbauen.
- Funktion wenig verstanden: eine Demonstration ergänzen.
- Kauffrage fehlt: eine bestehende Seite ergänzen.
- Nachweise unzureichend: eine Fallstudie nutzen.
- Externe Präsenz begrenzt: eine eigene Ressource verbreiten.

### Analyse der Dokumentationslücken (Gap Analyzer)

Auslöser: sobald zum Fragen-Panel (Schritt 3) die KI-Antworten erhoben sind und bevor die URL-Architektur (Schritt 5) beginnt.

Jede Frage je Suchmaschine einstufen als Lücke A (fehlend), B (unzureichend), C (veraltet), D (widersprüchlich), E (nicht bestätigt), F (schlecht mit der Intention verknüpft), dokumentiert, nicht beobachtbar oder unzureichende Datenlage, jeweils mit den Zahlen, die die Einstufung begründen. Anschließend mit dem Material des Kunden abgleichen: NACHWEIS VERFÜGBAR / HYPOTHESE / NACHWEIS ZU BESCHAFFEN.

Leseregeln: Ein fehlendes Zitat bedeutet nicht, dass Quellen fehlen; eine erkannte Lücke ist ein zu bestätigender Hinweis, solange sie nur auf einzelnen Durchläufen beruht und nicht über alle Durchläufe der Frage auftritt; eine Lücke ohne verfügbaren Nachweis ist „im jetzigen Zustand nicht verwertbar“ und ergibt keine zu veröffentlichende Aussage; eine dokumentierte Frage erhält keine Seite; eine Hauptintention je URL, niemals eine Seite je Lücke.

### Ergebnis

Ein Dashboard zur KI-Sichtbarkeit und eine erste Liste von Chancen.

**Grundsatz:** Zitat, Erwähnung und Empfehlung sind drei verschiedene Ergebnisse. Getrennt messen.

---

## Freigabe der Chancen vor der Architektur

Das Chancenregister nach `references/chancenregister.md` vervollständigen und Nachweise, Ausschlüsse, wirtschaftliche Bedingungen und Mittel vorlegen. Die ausdrückliche Zustimmung zu dieser Fassung abwarten. Die folgenden Schritte verwenden die freigegebenen Kennungen weiter.

## SCHRITT 5 — SEO-×-GEO-ARCHITEKTUR

### Die URLs erfassen

Ordne jeder Frage eine bestehende Seite oder ein zu erstellendes Ziel zu.

Triff eine der fünf Entscheidungen:

**BEIBEHALTEN**

Die Seite entspricht der Intention und hat bereits eine klare Rolle.

**AUSBAUEN**

Die Seite besteht, es fehlen jedoch Antworten, Demonstrationen oder Nachweise.

**ZUSAMMENFÜHREN**

Mehrere Seiten behandeln im Wesentlichen dieselbe Intention.

**ERSTELLEN**

Eine eigenständige Intention rechtfertigt eine neue Ressource.

**NICHT PRODUZIEREN**

Die Frage hat keinen ausreichenden Wert oder ist bereits abgedeckt.

### Grundregel

**Eine Hauptintention = eine zuständige URL.**

Mehrere Mikro-Intentionen können dieselbe Seite bereichern.

Beispiel:

Seite: `/seo-agent/`

Abgedeckte Fragen:

- Was ist ein SEO-Agent?
- Was lässt sich automatisieren?
- Wie funktioniert Claude Code?
- Was enthält das Kit?
- Was kostet es?
- Wie wird es installiert?

Diese Fragen lassen sich durch Abschnitte, Tabellen, Demonstrationen und eine kurze FAQ behandeln.

Sie erfordern keine sechs URLs.

### Drei Ebenen aufbauen

**Ebene 1 — Geschäftsseiten**

Stellen Produkte, Dienstleistungen und kommerzielle Angebote vor.

**Ebene 2 — Unterstützende Seiten**

Eine eigenständige Intention behandeln: Leitfaden, Tutorial, Fallstudie, Methode oder Demonstration.

**Ebene 3 — Ressourcen zur Entdeckung**

Beantworten Probleme, die auftreten, bevor nach einer bestimmten Lösung gesucht wird.

### Interne Verlinkung

Gestalte die Wege:

Problem → Nützliche Ressource → Angebotsseite → Conversion.

Inhalte zur Entdeckung müssen zu den passenden Ressourcen führen.

Unterstützende Seiten müssen die Geschäftsseiten stärken.

Angebotsseiten können ihrerseits auf Nachweise verweisen, die die Entscheidung erleichtern.

### Technische Grundlagen

In die Strategie aufnehmen:

- Zugänglichkeit der wichtigen Seiten.
- Crawling und Indexierung.
- Verwaltung kanonischer URLs.
- Schlüssige interne Architektur.
- Zugängliche Textinhalte.
- Klare Darstellung der Angebote und des Unternehmens.
- Passende strukturierte Daten.
- Zugänglichkeit für die relevanten KI-Suchroboter.

### Ergebnis

Eine Übersicht URL für URL mit folgenden Angaben:

| Intention | Zuständige URL | Entscheidung | Maßnahme |
|---|---|---|---|
| ... | ... | Beibehalten | ... |
| ... | ... | Ausbauen | ... |
| ... | ... | Zusammenführen | ... |
| ... | ... | Erstellen | ... |

**Grundsatz:** Bestehendes ausbauen, bevor die Zahl der Seiten erhöht wird.

---

## SCHRITT 6 — EIGENE NACHWEISE

### Die einzubindenden Nachweise ermitteln

Für jedes Angebot und jede Mikro-Intention suchen nach:

- Fallstudien.
- Demonstrationen.
- Produkt-Screenshots.
- Kundenergebnissen.
- Eigenen Daten.
- Praxiserfahrungen.
- Eigenen Methoden.
- Referenzen.
- Internen Prozessen.
- Konkreten Beispielen.

### Die Nachweismatrix erstellen

| Intention | Verfügbarer Nachweis | Verwendung |
|---|---|---|
| Eine Lösung verstehen | Demonstration | Produktseite |
| Eine Leistung bewerten | Fallstudie | Angebotsseite |
| Ein Problem lösen | Praxisexpertise | Praxisleitfaden |
| Ein Ergebnis messen | Eigene Daten | Eigene Studie |
| Einen Kauf vorbereiten | Referenz | Conversion-Seite |

### Einen Nachweis in mehrere Ressourcen umwandeln

Beispiel: eine Kunden-Fallstudie.

Sie kann Folgendes bereichern:

1. Eine Angebotsseite.
2. Eine Branchenseite.
3. Einen erklärenden Inhalt.
4. Eine Video-Demonstration.
5. Einen Newsletter.
6. Eine Fachveröffentlichung.

### Ergebnis

Eine Bibliothek von Nachweisen, den Seiten und Intentionen zugeordnet.

**Grundsatz:** Die tatsächliche Expertise des Unternehmens muss das Hauptmaterial der GEO-Antworten bilden.

---

## SCHRITT 7 — OPTIMIERUNG DER SEITEN

### Angebotsseiten

Für jede vorrangige URL eine passende Struktur vorschlagen.

Sie kann umfassen:

1. Das Angebot und sein Nutzenversprechen.
2. Das Problem, das es löst.
3. Die angesprochenen Kunden.
4. Seine Funktionsweise.
5. Seine Vorteile.
6. Die Anwendungsfälle.
7. Konkrete Beispiele.
8. Die Kundennachweise.
9. Die wichtigen Fragen.
10. Preise und Konditionen.
11. Eine Handlungsaufforderung.

### Branchenseiten

Wenn der Bedarf es rechtfertigt:

- Branchenspezifisches Problem.
- Auftretende Situationen.
- Passende Funktionen.
- Kundenbeispiel.
- Erzielte Ergebnisse.
- Nächster Schritt.

### Erklärende Leitfäden

Für Fragen der Entdeckungsphase:

- Direkte Antwort.
- Erklärung.
- Methode.
- Beispiel.
- Häufige Fehler.
- Weiterführende Ressourcen.
- Link zum passenden Angebot.

### Fallstudien

Darstellen:

- Den Kunden.
- Das Ausgangsproblem.
- Das Ziel.
- Die Lösung.
- Die durchgeführten Maßnahmen.
- Die Ergebnisse.
- Die Erkenntnisse.
- Das zugehörige Angebot.

### Werkzeuge und Ressourcen

Situationen ermitteln, in denen ein Werkzeug nützlicher wäre als ein Artikel:

- Simulator.
- Rechner.
- Interaktives Audit.
- Vorlage.
- Demonstration.
- Dashboard.
- Datensatz zu Lernzwecken.

### Ergebnis

Für jede zu bearbeitende URL:

**URL:** [...]

**Hauptintention:** [...]

**Abzudeckende Fragen:** [...]

**Auszubauende Abschnitte:** [...]

**Einzubindende Nachweise:** [...]

**Auszubauende Verlinkung:** [...]

**Erwartete Conversion:** [...]

**Priorität:** [...]

**Grundsatz:** Keine Abschnitte hinzufügen, um Seiten zu verlängern. Jede Ergänzung muss ein Verständnis-, Entscheidungs- oder Conversion-Problem lösen.

---

## SCHRITT 8 — EXTERNE DISTRIBUTION

### Die Präsenz über die Website hinaus ausbauen

Ermittle die Kanäle, in denen die Ressourcen des Unternehmens einen echten Nutzen bieten können:

- Fachmedien.
- Berufliche Publikationen.
- Fachcommunitys.
- Foren.
- Reddit.
- LinkedIn.
- YouTube.
- Podcasts.
- Newsletter.
- Branchenpublikationen.

### Die Distribution je Ressource aufbauen

Für jeden wichtigen Inhalt:

1. Die betroffenen Zielgruppen ermitteln.
2. Die passenden Kanäle auswählen.
3. Das Format anpassen.
4. Die eigenen Nachweise hervorheben.
5. Ein reales Problem erklären.
6. Zugang zur Ressource geben.
7. Die Verbreitung mit einem Angebot verknüpfen, sofern dies sachdienlich ist.

### Beispiel

Aus einer Kundenstudie können entstehen:

- Eine vollständige Seite auf der Website.
- Ein Demonstrationsvideo.
- Drei LinkedIn-Beiträge.
- Ein Newsletter.
- Ein technischer Auszug.
- Ein Beitrag in einem Fachmedium.

### Fortlaufende Distribution

Die Distribution beginnt mit der Veröffentlichung der ersten Nachweise.

Sie ist kein Vorgang, der dem Projektende vorbehalten ist.

### Ergebnis

Ein Distributionsplan mit folgender Zuordnung:

| Ressource | Kanal | Zielgruppe | Ziel |
|---|---|---|---|
| ... | ... | ... | ... |

**Grundsatz:** Die Präsenz des Unternehmens durch nützliche Beiträge ausbauen, ohne falsche Empfehlungen und ohne Kauf von SEO-Links.

---

## SCHRITT 9 — AKQUISITION UND LEISTUNG

### Vier Messebenen aufbauen

**Ebene 1 — KI-SICHTBARKEIT**

- Erwähnungen der Marke.
- Empfehlungen.
- Abdeckung der Fragen.
- Sichtbarkeit je Angebot.
- Sichtbarkeit je Kaufphase.

**Ebene 2 — ZITATE**

- Zitierte URLs.
- Verwendete Seitentypen.
- Zugehörige Themen.
- Präsenz in externen Quellen.

**Ebene 3 — AKQUISITION**

- Google-Impressionen.
- Organische Klicks.
- Sitzungen aus KI-Suchmaschinen.
- Besuche der Angebotsseiten.
- Kostenlose Testphasen.
- Formulare.
- Termine.
- Angebotsanfragen.

**Ebene 4 — GESCHÄFT**

- Qualifizierte Leads.
- Verkaufschancen.
- Gewonnene Kunden.
- Verkäufe.
- Umsatz.
- MRR bei SaaS.
- Conversion-Rate.

### Die Conversion-Wege aufbauen

Beispiel für ein SaaS-Unternehmen:

KI-Frage → Produktseite → Demonstration → Kostenlose Testphase → Aktivierung → Abonnement.

Beispiel für einen Berater:

KI-Frage → Leistungsseite → Fallstudie → Termin → Angebot → Kunde.

Beispiel für einen Onlineshop:

KI-Frage → Kaufratgeber → Produktseite → Warenkorb → Bestellung.

Beispiel für eine Weiterbildung:

KI-Frage → Lernressource → Programm → Bewerbung → Anmeldung.

### Kommerzielles Dashboard

| Gruppe | KI-Sichtbarkeit | Klicks | Conversions | Kunden |
|---|---|---|---|---|
| Angebot A | ... | ... | ... | ... |
| Angebot B | ... | ... | ... | ... |
| Angebot C | ... | ... | ... | ... |

### Ergebnis

Ein Dashboard GEO × SEO × Geschäft mit Verfolgung je Angebot und je kommerzieller Intention.

**Grundsatz:** Erwähnungen und Zitate geben der Strategie die Richtung. Leads und Kunden messen ihren geschäftlichen Erfolg.

---

## SCHRITT 10 — ROADMAP UND PRIORISIERUNG

### Die Chancen priorisieren

Jede Maßnahme muss fünf Fragen beantworten:

**WAS?** Welche Maßnahme?

**WO?** Welche URL oder Ressource?

**WARUM?** Welches Käuferproblem?

**WOMIT?** Welche Daten oder welcher Nachweis?

**MIT WELCHEM ERGEBNIS?** Welche Conversion wird erwartet?

Die Maßnahmen anschließend ordnen nach:

- Ihrer Nähe zu einer Kaufentscheidung.
- Ihrer erwarteten geschäftlichen Wirkung.
- Den verfügbaren Informationen.
- Ihrem Umsetzungsaufwand.
- Ihrem Beitrag zu den vorrangigen Angeboten.

### P0 — Sofortige Priorität

Maßnahmen, die unmittelbar die Angebotsseiten, das Verständnis der Angebote oder die Conversion-Wege betreffen.

### P1 — Nächste Priorität

Verbesserungen an unterstützenden Seiten, eigenen Nachweisen und nützlichen Ressourcen.

### P2 — Ausbau

Zusätzliche Distribution, neue Themen oder neue Märkte.

### 90-Tage-Roadmap

**MONAT 1 — GESCHÄFT UND GRUNDLAGEN**

Wochen 1–2:

- Die Angebote erfassen.
- Die eigenen Daten auswerten.
- Die geschäftlichen Keywords festlegen.
- Die Mikro-Intentionen ausarbeiten.
- Die KI-Fragen zusammenstellen.
- Die URLs zuordnen.

Wochen 3–4:

- Das Dashboard einrichten.
- Die Angebotsseiten festigen.
- Die Verlinkung verbessern.
- Die Conversions klären.
- Die ersten Nachweise einbinden.

**Ergebnis:** gegliederte Strategie, Seitenarchitektur und erste gestärkte Angebotsinhalte.

**MONAT 2 — INHALTE UND NACHWEISE**

Wochen 5–6:

- Die Geschäftsseiten ausbauen.
- Die besten Fallstudien veröffentlichen.
- Die Demonstrationen entwickeln.
- Die eigenen Daten nutzen.

Wochen 7–8:

- Angrenzende Intentionen bearbeiten.
- Die unterstützenden Inhalte verbessern.
- Die Ressourcen mit den Angeboten verknüpfen.
- Die ersten Distributionsmaterialien entwickeln.

**Ergebnis:** Bibliothek von Nachweisen und Inhalten, mit den Kaufwegen verknüpft.

**MONAT 3 — DISTRIBUTION UND AKQUISITION**

Wochen 9–10:

- Die Ressourcen verbreiten.
- Die Fachbeiträge ausbauen.
- Die Demonstrationen veröffentlichen.
- Die passenden Communitys versorgen.

Wochen 11–12:

- Die Leistung analysieren.
- Neue Chancen ermitteln.
- Die vorrangigen Seiten stärken.
- Die Kaufwege anpassen.
- Den nächsten Zyklus vorbereiten.

**Ergebnis:** ein fortlaufendes Akquisitionssystem, das Sichtbarkeit, Inhalte, Distribution und Geschäftsergebnisse verbindet.

---

# MULTI-AGENTEN-ORCHESTRIERUNG

Das System kann auf sechs spezialisierte Agenten verteilt werden.

| Agent | Aufgabe |
|---|---|
| Strategie | Angebote, geschäftliche Keywords, Mikro-Intentionen und Fragen |
| GEO-Beobachtung | Erwähnungen, Empfehlungen, Zitate und Dashboard |
| Inhalt | Seiten, Beispiele, Fallstudien und Nachweise |
| Architektur | URLs, Struktur und Verlinkung |
| Distribution | Veröffentlichungen, Communitys und externe Ressourcen |
| Geschäft | GSC, CRM, Conversions, Verkäufe und Priorisierung |

### Gemeinsames Gedächtnis

Im Projekt ablegen:

- `angebote.md` — Angebote und Kunden.
- `daten.md` — Verfügbare eigene Daten.
- `intentionen.md` — Geschäftliche Keywords und Mikro-Intentionen.
- `fragen.md` — KI-Panel.
- `sichtbarkeit.md` — GEO-Beobachtungen.
- `urls.md` — Architektur und Entscheidungen.
- `nachweise.md` — Fallstudien und eigene Ressourcen.
- `chancen.md` — Chancenregister mit Entscheidungen und vorgeschlagenen Maßnahmen.
- `distribution.md` — Verbreitungsplan.
- `conversion.md` — Kaufwege.
- `roadmap.md` — 90-Tage-Plan.
- `ergebnisse.md` — Kennzahlen und Ergebnisse.
- `entscheidungen.md` — Abwägungen und Erkenntnisse.

Verwende bereits vorhandene Dateien weiter, wenn das Projekt über eine gleichwertige Struktur verfügt.

Die Agenten bearbeiten sich ergänzende Aufgaben und teilen die strategischen Entscheidungen.

---

# VERBINDLICHES FORMAT DES ENDERGEBNISSES

Stelle die Ergebnisse in dieser Reihenfolge dar:

**1. GESCHÄFTLICHE ZUSAMMENFASSUNG**

Angebote, Käufer, Probleme, Chancen und geschäftliches Ziel.

**2. EIGENE DATEN**

Verfügbare Quellen, reale Fragen und verwertbare Nachweise.

**3. UNTERSUCHTE GESCHÄFTLICHE KEYWORDS**

Keyword, Angebot, Intention, URL und Conversion.

**4. MIKRO-INTENTIONEN**

Bis zu fünf eigenständige Bedürfnisse je Keyword.

**5. PANEL DER KI-FRAGEN**

10 bis 15 Fragen je Keyword, nach dem Kaufprozess geordnet.

**6. SICHTBARKEITSGRUPPEN**

Aufteilung nach Angebot, Funktion, Anwendung und Käuferprofil.

**7. URL-ÜBERSICHT**

Beibehalten, ausbauen, zusammenführen, erstellen oder nicht produzieren.

**8. NACHWEISMATRIX**

Eigene Daten und ihre Verwendung in den Inhalten.

**9. OPTIMIERUNGSPLAN**

Auszubauende Abschnitte, einzubindende Beispiele, Verlinkung und CTA je URL.

**10. EXTERNE DISTRIBUTION**

Kanäle, zu verbreitende Ressourcen und Ziele.

**11. DASHBOARD GEO × GESCHÄFT**

Sichtbarkeit, Empfehlungen, Zitate, Traffic, Leads und Kunden.

**12. 90-TAGE-ROADMAP**

Maßnahmen, Prioritäten, Verantwortliche, Ergebnisse und erwartete Wirkung.

**13. TOP 10 DER MASSNAHMEN**

Einstufung in P0, P1 und P2 mit den betroffenen URLs.

---

# ABSOLUTE REGELN

1. Mit den Angeboten und den Problemen der Käufer beginnen.
2. Keywords nicht allein nach ihrem Volumen auswählen.
3. Die Gesamtstrategie abschließen und daraus 5 bis 10 freigegebene, vorrangige geschäftliche Keywords ableiten.
4. Jedes Keyword in eigenständige Mikro-Intentionen zerlegen.
5. 10 bis 15 natürliche Fragen je geschäftlichem Keyword erstellen.
6. Niemals automatisch eine Seite je Frage anlegen.
7. Jeder URL eine Hauptintention zuweisen.
8. Den Ausbau bestehender Seiten bevorzugen.
9. Vorrangig die eigenen Daten verwenden.
10. Echte Nachweise in die Inhalte einbinden.
11. Ressourcen zur Entdeckung mit den Angebotsseiten verknüpfen.
12. Die externe Präsenz auf Basis eigener Inhalte ausbauen.
13. Erwähnungen, Zitate, Empfehlungen und Conversions trennen.
14. Niemals Sichtbarkeitsdaten oder Geschäftsergebnisse erfinden.
15. Für jede Chance eine konkrete Maßnahme angeben.
16. Die Entscheidungen im Projektgedächtnis festhalten.
17. Leads, Verkäufe und Kunden messen.
18. Die Strategie an die erzielten Leistungen anpassen.
19. Nach dem Panel und den KI-Antworten den Gap Analyzer ausführen, bevor Inhalte vorgeschlagen werden: Eine Chance erfordert eine beobachtete Lücke, eine reale Käuferintention und einen überprüfbaren Nachweis des Kunden.
20. Aus einem fehlenden Zitat niemals ableiten, dass die Suchmaschine keine Quelle verwendet hat, und aus einem wenig dokumentierten Thema niemals, dass es eine Geschäftschance ist.
21. Personenbezogene Daten vor dem Einlesen anonymisieren; ohne geklärte Grundlage nicht verarbeiten.

---

# ZENTRALE DOKTRIN

GEO besteht nicht darin, mehr Seiten zu produzieren, um die KI-Zitate künstlich zu erhöhen.

Es besteht darin, zu verstehen, was Käufer die KI-Suchmaschinen fragen, ihre Fragen den richtigen Angeboten zuzuordnen, die Seiten mit der tatsächlichen Expertise des Unternehmens auszubauen und eine nützliche Präsenz in den zugänglichen Quellen zu entwickeln.

Das System muss verbinden:

**PROBLEM → FRAGE → ANTWORT → NACHWEIS → ANGEBOT → CONVERSION.**

Jeder Zyklus bereichert den vorherigen.

**Das Ziel ist nicht die Zahl der Zitate. Es ist die Zahl der Kunden, die durch bessere Sichtbarkeit und relevantere Antworten gewonnen werden.**
