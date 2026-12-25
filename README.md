# Knotenkunde für FreeGEOS

Die wichtigsten Knoten von Pfadfindern und Feuerwehr, Schritt für Schritt am
Bildschirm oder als Blatt zum Ausdrucken.

![Übersicht](bilder/uebersicht.png)
![Schritt](bilder/schritt.png)
![Alle Schritte](bilder/alle.png)
![Ausdruck](bilder/ausdruck.png)

## Installation

`fertig/KNOTEN.GEO` in den Ordner `WORLD` kopieren und **Knotenkunde** öffnen.
`KNOTENEC.GEO` ist die Fehlerprüf-Version für ein EC-System.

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
Strg+A alle Schritte, Strg+N/V nächster/voriger Knoten, F1 Hilfe.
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

2026 © Johannes Möller, Syhra – Apache-Lizenz 2.0
