# Knotenkunde für FreeGEOS

**Hilfe neu gesetzt (2. Januar 2027):** Inhaltsverzeichnis mit eingerückten blauen Pfeilen, Schrift und Abstände wie in den Originalhilfen. Die Taste F1 und das Fragezeichen öffnen sie wie bisher. Am Programm ändert sich nichts, es genügt, `fertig/KNOTENH.000` nach `USERDATA\HELP` zu kopieren. Der Text steht in `hilfe/knotenkunde.txt`, gebaut wird mit
`python3 tools/hilfe.py hilfe/knotenkunde.txt "Knotenkunde Hilfe" fertig/KNOTENH.000`.

**Version 1.0.5 (29. Dezember 2026):** GitHub-Stand `7c14790` und lokales 1.0.4 zusammengeführt: Das Info-Logo (`Knotenkunde/klogo.goh`) hat jetzt die Endemarke `GSEndString()` aus dem GitHub-Stand und behält Maske (`BMT_MASK`) und `color8` aus 1.0.4, also durchsichtig statt grauem Quadrat. Ohne Endemarke zeigte das Info-Fenster unter ISUI 1280×1024 ab dem zweiten Öffnen Schraffur/Linien (Minimal-App: ohne 8/8 Varianten mit Artefakten, mit zweimal 5× pixelgleich sauber). Sonst unverändert. Von Johannes bestätigt und hochgeladen.

Version 1.0.4 (28. Dezember 2026): Das JME-Logo im Info-Fenster ist jetzt durchsichtig (transparent) statt auf einem grauen Quadrat zu stehen – `Knotenkunde/klogo.goh` hat dafür eine Masken-Ebene (`BMT_MASK`) bekommen, übernommen vom GeoWeihnacht-Logo, dessen Farb-Ebene byte-identisch zum bisherigen Knotenkunde-Logo ist; kein Logo-Pixel wurde geändert, ohne Maske malte GEOS den grauen Bildhintergrund (Farbindex 7) als Quadrat mit. Sonst unverändert.

**Version 1.0.3 (28. Dezember 2026):** Im Info-Fenster steht jetzt zusätzlich „Programmiert mit Hilfe von KI (Muse, ChatGPT und Claude)“. Sonst unverändert gegenüber 1.0.2.

Die wichtigsten Knoten von Pfadfindern und Feuerwehr, Schritt für Schritt am
Bildschirm oder als Blatt zum Ausdrucken.

![Übersicht](bilder/uebersicht.png)
![Schritt](bilder/schritt.png)
![Alle Schritte](bilder/alle.png)
![Ausdruck](bilder/ausdruck.png)

## Installation

`fertig/KNOTEN.GEO` in den Ordner `WORLD` kopieren und **Knotenkunde** öffnen.
`KNOTENEC.GEO` ist die Fehlerprüf-Version für ein EC-System.

Die echte Hilfe `fertig/KNOTENH.000` (Langname „Knotenkunde Hilfe“) in den
Ordner `USERDATA\HELP` kopieren; sie öffnet sich mit F1 oder dem
Fragezeichen in der Titelleiste und zeigt zuerst die Inhaltsseite (TOC)
mit anklickbaren Themen. Quelle ist `hilfe/knotenkunde.txt`.

![Knotenkunde Hilfe](bilder/hilfe-f1.png)

## Die Knoten

| Art | Knoten |
|---|---|
| Grundlagen | Grundbegriffe, Überhandknoten, Achterknoten* |
| Schlaufen | Achter gelegt*, Achter gesteckt*, Palstek* (Pfahlstich) |
| Verbinden | Kreuzknoten*, Schotenstek* (Schotenstich), Doppelter Schotenstek, Spierenstich*, Fischerknoten, Bandschlingenknoten |
| Befestigen | Halber Schlag*, Mastwurf gelegt* und gestochen*, Zimmermannsschlag*, Doppelter Ankerstich*, Zwei halbe Schläge |
| Bremsen und Klemmen | Halbmastwurf* (HMS), Prusikknoten, Zeltspannknoten |
| Bünde | Kreuzbund, Diagonalbund, Parallelbund |

\* gehört auch zur Feuerwehr. Grundlage ist der Leitfaden „Knoten und Stiche“
des Niedersächsischen Landesamtes für Brand- und Katastrophenschutz zur FwDV 1.
Der Brustbund fehlt absichtlich: Er gehört in die praktische Ausbildung.

**Das Programm ersetzt keine Ausbildung. Knoten, an denen Menschen hängen,
immer von einer ausgebildeten Person prüfen lassen.**

## Drucken

*Datei → Drucken* (Strg+P), Papier A4:

- **Anleitung** des gewählten Knotens, eine Seite
- **Heft**: alle angezeigten Knoten, je eine Seite
- **Übersichtsblatt** zum Aushängen
- **Knotenpass** zum Abhaken, mit Platz für Datum und Unterschrift

Heft, Übersichtsblatt und Knotenpass richten sich nach *Knoten → Anzeigen*:
Mit „Feuerwehr“ entsteht zum Beispiel ein Heft nur für die Jugendfeuerwehr.
Beispiele liegen als PDF in `fertig`.

## Bedienung

Klick auf ein Bild öffnet den Knoten. **← →** blättern, **↑ ↓** wechseln den
Knoten, **Esc** Übersicht, **Pos1/Ende** Infoseite/letzter Schritt,
Strg+A alle Schritte, Strg+N/V nächster/voriger Knoten, F1 oder
Fragezeichen Hilfe.
*Optionen*: Seilfarbe (Natur, Rot, Weiß, Grün) und Hervorheben.

Am Bildschirm erscheint alles in der Systemschrift (normalerweise Berkeley),
gedruckt wird mit URW Sans.

## Quelltext

| Datei | Inhalt |
|---|---|
| `knoten.goc` | Klassen, Menüs, Druckdialog, Zustand, Nachrichten – hier anfangen |
| `kbild.goh` | ein Bild zeichnen, für Bildschirm und Drucker |
| `kseite.goh` | Bildschirmseiten |
| `kdruck.goh` | Druckseiten |
| `kablauf.goh` | Ablauf, Maus, Tastatur, Einstellungen |
| `kdaten.goh` | erzeugt aus `tools/knoten.py` |

## Knoten ändern oder ergänzen

`tools/knoten.py` enthält Texte und Schritte, `tools/formen.py` den Verlauf der
Seile: Stützpunkte und zu jeder Kreuzung, ob das Seil oben oder unten liegt.
Passen die Angaben nicht zusammen, bricht das Programm ab.

```
pip install numpy pillow cairocffi
python3 tools/test_knoten.py         (prüft die Grundknoten mathematisch)
python3 tools/bogen.py bogen.png     (alle Schritte als Bild)
python3 tools/gen_knoten.py          (schreibt kdaten.goh)
```

`test_knoten.py` berechnet Knoteninvarianten (Alexander-Polynom) für
Überhandknoten, Achter, Kreuzknoten, Spierenstich, Schotenstek, Palstek,
Mastwurf und Halbmastwurf. Die anderen Knoten sind nach Augenschein geprüft.

Kommen Knoten dazu, in `knoten.gp` je eine Zeile `resource KnotNN` ergänzen.

## Bauen

```
copy Knotenkunde %LOCAL_ROOT%\Appl\Knotenkunde
cd %LOCAL_ROOT%\Appl\Knotenkunde
mkmf
pmake depend
pmake knotenec.geo
pmake knoten.geo
```

Kennung `KNOT`, Hersteller-ID 16506.

## Änderungen

- 1.0.2: Sprechende Variablennamen im Quelltext (z. B. `selectedKnot`,
  `visibleKnots`, `highlightNewRope` statt `sSel`, `sVis`, `sHot`),
  Verhalten unverändert.
- 1.0.1: Echte Hilfe (KNOTENH.000 nach USERDATA\HELP). F1 löst die Hilfe
  nicht mehr selbst aus, sondern reicht die Taste an die Oberfläche
  weiter, die sie über ATTR_GEN_HELP_FILE und ATTR_GEN_HELP_CONTEXT
  „TOC“ öffnet – wie das Fragezeichen.

2026 © Johannes Möller, Syhra – Apache-Lizenz 2.0
