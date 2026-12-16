# Umfang und Herkunft — neue Aufträge

Die folgenden Startmuster dienen der Exploration. Eine generierte Formulierung bleibt eine Hypothese, auch wenn sie natürlich wirkt. Eine Wettbewerberseite belegt nicht, dass ein Käufer die Frage gestellt hat. Original, Auszug, Quelle, Datum, Umfang und Status festhalten. Hypothetische semantische Gruppen von tatsächlich geprüfter SERP-Überschneidung unterscheiden. Über die Auswahl entscheiden die drei begründeten Kriterien, die Machbarkeit und die Mittel (`chancenregister.md`), kein Score. Die folgenden Angaben zum Zitationsweg sind Hypothesen, die mit den erhobenen Antworten abzugleichen sind, keine gesicherten Mechanismen und keine garantierten Fristen.

# Query Universe: die 10 Familien, die Startmuster, der Filter

## Grundsatz

Man generiert **nach Intention und ordnet danach ein**. Niemals umgekehrt. Wer von Kategorien ausgeht, erhält Strategie-Etiketten statt Anfragen: Bezeichnungen, die niemand eintippt und niemand fragt.

Jede Anfrage wird zweimal geschrieben, wenn sich die beiden Formen unterscheiden:

- **getippte Form**: was ein Mensch bei Google eingibt, kurz, ohne Verb;
- **gefragte Form**: was ein Mensch einer KI schreibt, ein ganzer Satz mit seiner Einschränkung.

Beispiel: `ki notiz tool deutschland` und „Welches KI-Notiztool wird in Deutschland gehostet?“. Die zweite Form kann im Keyword Planner null wert sein und in generierten Antworten viel.

## Die 10 Familien und ihre Startmuster

### A. Generisch
Nur die Kategorie, ohne Einschränkung.
```
beste [Kategorie]
[Kategorie] KI
Software [Problem]
Tool [Problem]
Lösung [Problem]
top [Kategorie]
```
Zitationsweg: Gedächtnis des Modells. Lässt sich nicht durch eine Seite gewinnen.

### B. Problem
Das Problem vor der Lösung. Der Käufer kennt die Kategorie noch nicht.
```
wie [Problem lösen]
Tool für [Problem]
[Prozess] automatisieren
[Kosten / Zeit / Fehler] reduzieren
[manuellen Prozess] ersetzen
nicht mehr [lästige Aufgabe]
```

### C. Anwendungsfall
Persona, Branche, Größe.
```
[Kategorie] für Vertriebsmitarbeiter
[Kategorie] für HR
[Kategorie] für Agenturen
[Kategorie] für KMU
[Kategorie] für Großunternehmen
[Kategorie] für [regulierte Branche]
```

### D. Funktion
Die genau gesuchte Fähigkeit.
```
Tool mit [Funktion]
Software, die [Funktion] ermöglicht
[Funktion] automatisch
bestes Tool für [Funktion]
```

### E. Integration
Das Tool, das der Käufer bereits im Einsatz hat.
```
[Kategorie] + [CRM]
Integration [Tool] [Kategorie]
[Kategorie] kompatibel mit [Tool]
[Kategorie] mit [Tool] verbinden
```
Zitationsweg: Anbieterseite. In dieser Familie wird eine gut gemachte Seite am schnellsten zitiert, weil nur wenige die Integration ausführlich dokumentieren.

### F. Geografisch und regulatorisch
Die Einschränkung durch Gebiet oder Recht. Oft ohne Google-Volumen, oft intensiv bei KI gefragt.
```
beste [Kategorie] in [Land]
[Kategorie] deutsch / europäisch
[Kategorie] konform mit [Vorschrift]
[Kategorie] gehostet in [Land]
[Kategorie] zertifiziert nach [Norm]
```

### G. Vergleich
Zwei Namen in derselben Anfrage.
```
[A] vs [B]
[A] oder [B]
Unterschied zwischen [A] und [B]
```

### H. Alternative
Der Ersatz eines vorhandenen Tools.
```
Alternative zu [Tool]
beste Alternative zu [Tool]
[Tool] ersetzen
[Tool] Pendant in [Land]
```

### I. Transaktional
Preis und Kauf.
```
Preis [Kategorie]
[Produkt] Preise
was kostet [Kategorie]
[Kategorie] kostenlos
[Kategorie] für Unternehmen
```

### J. Erklärend
Das Konzept, noch vor jedem Kauf.
```
was ist [Konzept]
wie funktioniert [Konzept]
Vorteile [Konzept]
[Konzept] vs [Konzept]
```
Zitationsweg: Autorität. Dient der Entität und der Verlinkung, nicht der Conversion.

## Der Filter auf menschliche Fragbarkeit, blockierend

Eine Anfrage besteht nur, wenn sie alle drei Punkte erfüllt:

1. **Ein Mensch würde sie genau so eintippen oder stellen.** Test: laut vorlesen. Klingt sie wie eine Rubrikenüberschrift, wird sie verworfen.
2. **Sie trägt eine erkennbare Intention.** Es ist klar, was die Person mit der Frage erreichen will.
3. **Sie wurde nicht erfunden, um eine Familie zu füllen.** Eine Familie mit nur drei realen Anfragen bleibt bei drei.

Typische Ablehnungen: „innovative Lösung für [Kategorie]“, „[Kategorie] der nächsten Generation“, „[Kategorie] optimieren“, „[Kategorie] für anspruchsvolle Profis“. Das sind Etiketten, keine Anfragen.

## Wo reale Anfragen zu finden sind, bevor man welche erfindet

Nach Zuverlässigkeit geordnet:

1. **Search Console des Kunden**: was bereits Impressionen erzeugt, auch ohne Klick.
2. **Interne Quellen**: Support-Tickets, Transkripte von Demos, Fragen aus Vertriebsterminen. Hier finden sich die genauen Worte der Käufer und ihre Einwände.
3. **People Also Ask und Vorschläge** zur Kategorie.
4. **Reddit und Foren** der Branche: Die Originalzitate liefern die natürliche Formulierung.
5. **Bereits platzierte Seiten** zur Kategorie: die Fragen, die sie behandeln.
6. **Keyword Planner**, um ein Volumen zu bestätigen oder zu widerlegen, niemals um die Liste zu generieren.

Eine Anfrage, die aus keiner dieser sechs Quellen stammt, wird im Ergebnis als abgeleitet gekennzeichnet.

## Spalten der Datei `data/queries.csv`

Bestand aller geprüften Anfragen. Die Datei speist Dashboard und Erhebungsbogen. Sie trifft keine Auswahl; diese steht in `chancen.md`. `priorite` erst nach der Freigabe der Chancen mit P0, P1 oder P2 füllen:

```
query,intention,priorite,chemin_citation,type_page,cluster,justification
```

Zwei optionale Spalten, die das Dashboard ignoriert, die aber beim Gegenlesen helfen: `forme_posee` (der vollständige Satz, wie er einer KI gestellt wird) und `source` (woher die Anfrage stammt, aus den sechs oben genannten Quellen).

`chemin_citation` nimmt drei Werte an: `recherche_directe` (direkte Suche), `memoire_modele` (Gedächtnis des Modells), `page_editeur` (Anbieterseite). Diese Spalte bestimmt die Maßnahme, nicht die Priorität allein. Eine Anfrage mit `memoire_modele` wird nicht durch eine Seite bearbeitet, und das ist dem Kunden zu sagen, statt ihm einen Artikel zu verkaufen.

## In jedes Ergebnis aufzunehmender Vorbehalt

Der Keyword Planner fasst Anfragen zusammen und schneidet den Long Tail unterhalb seiner Meldeschwelle ab. „Keine Daten“ bedeutet nicht null Suchanfragen. Die Search Console beschreibt die Nachfrage, bei der diese Website erscheint, in den Grenzen ihres Exports; sie beschreibt nicht die gesamte Nachfrage des Marktes. Ist der Zugang nicht freigegeben, dies vermerken, mit dem Datum der Anfrage.
