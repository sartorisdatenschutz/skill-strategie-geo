# Nachweise, Entitäten, Autorität durch Dritte, Daten-Assets

## 1. Proof Map

Eine Zeile je wichtiger Aussage. Eine Aussage ist wichtig, wenn sie in eine Kaufentscheidung einfließt oder auf mehreren Seiten wiederkehrt.

| Aussage | Quelle | Typ | Vertrauen |
|---|---|---|---|
| Integration mit [Tool] | Produktdokumentation | Erstquelle | hoch |
| [X] % Transkriptionsgenauigkeit | interne Studie | Erstquelle | mittel |
| Im Einsatz bei [Kunde] | freigegebene Fallstudie | Erstquelle | hoch |
| Besser als [Tool] bei [Kriterium] | unabhängiger Test | Drittquelle | hoch |

**Erstquelle**: Dokumentation, interne Daten, eigene Studien, Fallstudien, eigene Statistiken.

**Drittquelle**: Presse, G2, Capterra, Reddit, Blogs, Analysten, unabhängige Tests.

Drei Vertrauensstufen:

- **Hoch**: Die Quelle ist öffentlich, datiert und für Leser überprüfbar.
- **Mittel**: Die Quelle existiert, ist aber intern, unveröffentlicht oder nicht reproduzierbar.
- **Niedrig**: Die Quelle beruht auf Eigenangaben, ist alt oder nicht mehr auffindbar.

Eine Aussage mit niedrigem Vertrauen wird nicht unverändert veröffentlicht.

## 2. Proof Gap Analysis

```
Aussage:
Aktueller Nachweis:
Risiko:
Empfehlung:
```

Zwei Lesebeispiele:

```
Aussage: „Das Produkt ist das genaueste am Markt“
Aktueller Nachweis: keine unabhängige Quelle
Risiko: hoch
Empfehlung: Aussage entfernen oder ein reproduzierbares Benchmark mit veröffentlichter Methode erstellen
```

```
Aussage: „DSGVO-konform“
Aktueller Nachweis: eine Seite mit Rechtstexten
Risiko: mittel
Empfehlung: Hosting, AVV, Sicherheitsmaßnahmen, Speicherfristen und Liste der Unterauftragsverarbeiter veröffentlichen
```

Die Risikostufe bestimmt die Maßnahme:

- **hoch**: Die Aussage wird von der Seite genommen, solange der Nachweis fehlt;
- **mittel**: Die Aussage bleibt, wird aber um die überprüfbaren Angaben ergänzt, die sie stützen;
- **gering**: Die Aussage bleibt, der Nachweis wird eingeplant.

## 3. Entitätsgraph

```
MARKE
 ├── PRODUKT
 ├── KATEGORIE
 ├── FUNKTIONEN
 ├── ANWENDUNGSFÄLLE
 ├── BRANCHEN
 ├── PERSONAS
 ├── INTEGRATIONEN
 ├── MARKTAKTEURE
 ├── ALTERNATIVEN
 ├── KUNDEN
 └── NACHWEISE
```

Eine nützliche Seite stärkt mehrere Beziehungen auf einmal. Beispiel einer Kette: Marke, Kategorie, Anwendungsfall im Vertrieb, CRM, benannte Integration, Transkription, Protokoll.

### Prüfung der externen Konsistenz, vor jeder Produktion

1. Erheben, was Drittquellen bereits zu den Fakten der Entität sagen: Rechtsform, Land, Hosting, Zertifizierungen, Sprachen, Preise.
2. Mit den Angaben der Website vergleichen.
3. Die Widersprüche auflisten.

Ein Widerspruch bei einem kaufentscheidenden Fakt ist die erste Baustelle, noch vor jeder neuen Seite. Solange er besteht, hat eine generierte Antwort, die Quellen abgleicht, keinen stabilen Fakt zur Wiedergabe; sie lässt die Entität weg oder bleibt ausweichend.

Reihenfolge der Korrektur: zuerst die Website, dann die von der Marke verwalteten Einträge, dann Seiten Dritter über eine sachliche Korrekturanfrage mit Beleg.

Formulierung: ein Fakt, eine einzige Formulierung, überall identisch wiederholt. Zwei benachbarte Fakten, die zusammen genannt werden, werden niemals zu einer einzigen Verkürzung verschmolzen.

## 4. Plan für Autorität durch Dritte

```
ZIEL
Warum es relevant ist:
Thema:
Zu liefernder Nachweis:
Inhaltlicher Ansatz:
Kontaktaufnahme:
```

Durchzugehende Zielgruppen: Branchenmedien, Vergleichsportale und Verzeichnisse, Communitys, Podcasts, Newsletter, anerkannte Fachleute, Berufsverbände, Technologiepartner, Kunden, Analysten.

Anfangspriorität: Einträge, die die Marke bereits verwaltet und die einen falschen oder unvollständigen Fakt enthalten. Ihre Korrektur kostet eine Anfrage und bringt eine zusätzliche konsistente Quelle.

Verboten: gefälschte Bewertungen, gegen nicht offengelegte Gegenleistung eingeholte Bewertungen, Linkkauf, platzierte Inhalte ohne Angabe ihrer Herkunft, erfundene Zitate.

## 5. Daten-Assets

```
DATEN-ASSET
Name:
Beantwortete Frage:
Datensatz:
Methodik:
Stichprobe:
Aktualisierungsintervall:
Diagramme:
Download:
Expertenkommentar:
Presseansatz:
Mögliche Zitate:
```

Mögliche Formen: Benchmark, Jahresstudie, Datensatz, Index, Bericht, anonymisierte Statistiken, Umfrage, Rechner, Beobachtungsstelle.

Drei Bedingungen, damit ein Asset zitiert wird:

- es beantwortet eine Frage, die sonst niemand beziffert;
- seine Methode ist veröffentlicht und reproduzierbar;
- seine Stichprobe ist beschrieben, einschließlich ihrer Grenzen.

Ein Asset ohne veröffentlichte Methode ist keine Studie, sondern eine Behauptung mit Diagramm.

Bei Kundendaten gilt der Abschnitt „Datenschutz vor der Auswertung“ in `SKILL.md`: anonymisieren vor dem Einlesen, Genehmigung prüfen vor der Veröffentlichung.
