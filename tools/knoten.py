"""Alle Knoten: Texte, Schritte und Bilder. Hier wird ergaenzt und geaendert.

Ein Schritt ist (Text, Bild, bis, zug):
    bis  je Seil der Stuetzpunkt, bis zu dem es schon liegt (None = ganz, 0 = noch nicht da)
    zug  True: Pfeile an allen Enden (festziehen)
Was seit dem vorigen Schritt mit demselben Bild dazukam, wird hervorgehoben."""
import formen as f

ARTEN = ['Grundlagen', 'Schlaufen', 'Verbinden', 'Befestigen', 'Bremsen und Klemmen', 'Bünde']
P, F = 1, 2                 # Pfadfinder, Feuerwehr
K = []

# Trennstelle langer Namen fuer die Karten der Uebersicht (zweizeilig);
# Namen aus zwei Woertern werden am letzten Leerzeichen getrennt
TRENNUNG = {
    'Grundbegriffe': 'Grund-/begriffe', 'Überhandknoten': 'Überhand-/knoten', 'Achterknoten': 'Achter-/knoten',
    'Kreuzknoten': 'Kreuz-/knoten', 'Schotenstek': 'Schoten-/stek', 'Spierenstich': 'Spieren-/stich',
    'Fischerknoten': 'Fischer-/knoten', 'Bandschlingenknoten': 'Bandschlingen-/knoten',
    'Zimmermannsschlag': 'Zimmermanns-/schlag', 'Halbmastwurf': 'Halbmast-/wurf', 'Prusikknoten': 'Prusik-/knoten',
    'Zeltspannknoten': 'Zeltspann-/knoten', 'Diagonalbund': 'Diagonal-/bund', 'Parallelbund': 'Parallel-/bund'}


def knoten(name, auch, art, wer, stufe, zweck, achtung, *schritte):
    K.append(dict(name=name, auch=auch, art=art, wer=wer, stufe=stufe, zweck=zweck, achtung=achtung,
                  schritte=schritte))


NV = None                   # nichts hervorheben

knoten('Grundbegriffe', 'Seilkunde', 0, P | F, 1,
       'Diese Wörter kommen in allen Anleitungen vor. Wer sie kennt, versteht jeden Knoten schneller.',
       'Das Programm ersetzt keine Ausbildung. Wo ein Mensch am Seil hängt, muss immer eine ausgebildete Person den Knoten prüfen.',
       ('Loses Ende: das kurze Ende, mit dem man knotet (rote Kappe). Stehendes Seil: der lange Teil, der die Last trägt.',
        f.begriff_enden(), NV, False),
       ('Bucht: Das Seil wird umgelegt, ohne dass es sich kreuzt.', f.begriff_bucht(), NV, False),
       ('Auge: Das Seil wird im Kreis gelegt und kreuzt sich dabei einmal.', f.begriff_auge(), NV, False),
       ('Rundtörn: Das Seil läuft zweimal vorn über die Stange. Das bremst und nimmt dem Knoten Last ab.',
        f.begriff_toern(), NV, False),
       ('Halber Schlag: einmal um die Stange und unter dem eigenen Seil durch. Er steckt in vielen Knoten.',
        f.halber_schlag(), NV, False))

b = f.ueberhand()
knoten('Überhandknoten', 'einfacher Knoten', 0, P, 1,
       'Dicker Punkt im Seil: verhindert, dass ein Ende durch eine Öse rutscht oder ausfranst.',
       'Zieht sich unter Last sehr fest und ist dann schwer zu lösen.',
       ('Ein Auge legen. Das lose Ende liegt oben.', b, [9.5], False),
       ('Das lose Ende hinten herum führen und von hinten durch das Auge stecken.', b, NV, False),
       ('An beiden Seiten festziehen.', b, NV, True))

b = f.achter()
knoten('Achterknoten', 'einfacher Achter, Achtknoten', 0, P | F, 1,
       'Stopper am Seilende und Grundform der Achterschlaufe. Dicker als der Überhandknoten und leichter zu lösen.',
       'Am fertigen Knoten muss die Form einer 8 gut zu sehen sein.',
       ('Eine Bucht legen und das lose Ende hinter dem stehenden Seil durchführen.', b, [9], False),
       ('Das Ende vorn über das stehende Seil zurücklegen.', b, [13.4], False),
       ('Das Ende von hinten durch die erste Bucht stecken.', b, NV, False),
       ('An beiden Seiten festziehen.', b, NV, True))

b = f.achter_gelegt(None)
knoten('Achter gelegt', 'Achterschlaufe, doppelter Achterknoten', 1, P | F, 2,
       'Feste Schlaufe zum Einhängen in einen Karabiner. Hält auch bei wechselnder Last.',
       'Beide Stränge liegen überall nebeneinander und kreuzen sich nicht. Die Feuerwehr sichert das lose Ende mit einem Spierenstich.',
       ('Das Seil doppelt nehmen. Die Bucht ist jetzt das "Ende", mit dem geknotet wird.', f.achter_gelegt(3.2), NV, False),
       ('Die Bucht hinter dem doppelten Seil durchführen.', f.achter_gelegt(9), NV, False),
       ('Vorn über das doppelte Seil zurücklegen, sodass eine 8 entsteht.', f.achter_gelegt(13.4), NV, False),
       ('Die Bucht von hinten durch das erste Auge stecken: Die Schlaufe ist fertig.', b, NV, False),
       ('Die Stränge ordnen und alle einzeln festziehen.', b, NV, True))

b = f.achter_gesteckt()
n, m = b.n
knoten('Achter gesteckt', 'gesteckte Achterschlaufe', 1, P | F, 3,
       'Dieselbe Schlaufe, aber um einen Baum, durch einen Ring oder einen Gurt gesteckt, wenn man sie nicht überstreifen kann.',
       'Das Ende muss dem ersten Achter auf ganzer Länge genau folgen. Mindestens 10 Seildicken Ende stehen lassen und mit Spierenstich sichern.',
       ('Einen Achterknoten machen und ein langes Ende übrig lassen (etwa 1 m).', b, [n - 1], False),
       ('Das Ende um den Baum oder durch den Ring führen.', b, [n + m + 2], False),
       ('Neben dem ersten Strang zurückstecken, immer genau daneben.', b, [n + m + int(n * .55)], False),
       ('Weiter folgen, bis das Ende neben dem stehenden Seil herauskommt.', b, NV, False),
       ('Die Stränge ordnen und alle einzeln festziehen.', b, NV, True))

b = f.palstek()
knoten('Palstek', 'Pfahlstich, Bulin', 1, P | F, 3,
       'Schlaufe, die sich nicht zuzieht und nach der Last wieder leicht aufgeht: für Pfahl, Ring, Bootsleine und zum Einbinden.',
       'Nur am langen Seil belasten, nie die Schlaufe auseinanderziehen. Das lose Ende mit einem Spierenstich an der Schlaufe sichern, nicht am langen Seil.',
       ('Ein kleines Auge legen. Das Seil zur Schlaufe hin liegt oben.', b, [14.3], False),
       ('Die Schlaufe so groß wie nötig machen. Das Ende von hinten durch das Auge nach oben stecken.', b, [23.6], False),
       ('Das Ende hinter dem stehenden Seil herumführen.', b, [27], False),
       ('Von vorn wieder durch das Auge zurückstecken. Das Ende liegt innen in der Schlaufe.', b, NV, False),
       ('Ende und Schlaufe festhalten und am stehenden Seil festziehen.', b, NV, True))

b = f.kreuzknoten()
knoten('Kreuzknoten', 'Weberknoten, Reffknoten', 2, P | F, 1,
       'Verbindet zwei gleich dicke Schnüre: Pakete, Dreiecktuch, Halstuch. Liegt flach und lässt sich leicht öffnen.',
       'Nicht für Lasten und nie zur Sicherung von Menschen. Liegen die kurzen Enden auf verschiedenen Seiten, ist der Knoten falsch und rutscht.',
       ('Beide Enden einmal umeinanderschlingen.', b, [6.5, 6.5], False),
       ('Noch einmal, aber andersherum: Das Ende, das vorn liegt, bleibt vorn.', b, NV, False),
       ('Festziehen. Beide kurzen Enden liegen auf derselben Seite.', b, NV, True))

b = f.schotenstek()
knoten('Schotenstek', 'Schotenstich, einfacher Schotstek', 2, P | F, 2,
       'Verbindet zwei Seile, auch wenn sie verschieden dick sind. Hält auch an der Öse einer Zeltplane.',
       'Nicht zur Sicherung von Menschen. Ohne Zug kann er sich lockern. Beide kurzen Enden liegen auf derselben Seite.',
       ('Mit dem dickeren Seil eine Bucht legen.', b, [None, 0], False),
       ('Das dünnere Seil von hinten durch die Bucht stecken.', b, [None, 5.2], False),
       ('Hinter beiden Strängen der Bucht herumführen.', b, [None, 10.6], False),
       ('Vorn unter dem eigenen Seil durchstecken, nicht durch die Bucht zurück.', b, NV, False),
       ('An den langen Seilen festziehen.', b, NV, True))

b = f.schotenstek_doppelt()
knoten('Doppelter Schotenstek', 'doppelter Schotstek', 2, P, 3,
       'Wie der Schotenstek, aber sicherer: für glatte oder sehr verschieden dicke Seile.',
       'Nicht zur Sicherung von Menschen. Die beiden Windungen liegen nebeneinander und nicht übereinander.',
       ('Mit dem dickeren Seil eine Bucht legen, das dünnere von hinten hindurchstecken.', b, [None, 5.8], False),
       ('Einmal um die Bucht herum und unter dem eigenen Seil durch, wie beim Schotenstek.', b, [None, 14.6], False),
       ('Ein zweites Mal herum und wieder unter dem eigenen Seil durch.', b, NV, False),
       ('An den langen Seilen festziehen.', b, NV, True))

b = f.spierenstich()
knoten('Spierenstich', 'Sicherungsknoten', 2, P | F, 1,
       'Sichert das lose Ende eines anderen Knotens am stehenden Seil (hier blau), damit sich nichts lösen kann.',
       'Dicht an den Knoten schieben, den er sichern soll. Mastwurf, Palstek und Achter werden so gesichert.',
       ('Das lose Ende neben das stehende Seil legen und vorn darüberschlagen.', b, [None, 8], False),
       ('Hinter beiden Seilen herumführen.', b, [None, 12], False),
       ('Durch das entstandene Auge stecken.', b, NV, False),
       ('Festziehen und an den Knoten schieben.', b, NV, True))

b = f.fischer()
knoten('Fischerknoten', 'zwei Spierenstiche', 2, P, 2,
       'Verbindet zwei dünne, gleich dicke Schnüre. Zwei Spierenstiche, die sich gegeneinander ziehen.',
       'Für Reepschnur-Schlingen zum Klettern jeden Spierenstich doppelt legen und das von Fachleuten zeigen lassen.',
       ('Beide Seile gegenläufig nebeneinanderlegen.', b, [3.6, 4], False),
       ('Mit dem hellen Ende einen Spierenstich um das blaue Seil machen.', b, [None, 4], False),
       ('Mit dem blauen Ende einen Spierenstich um das helle Seil machen.', b, NV, False),
       ('An den langen Seilen ziehen, bis beide Knoten aneinanderliegen.', b, NV, True))

b = f.bandschlinge()
q = len(b.seile[1].marks) - 1
knoten('Bandschlingenknoten', 'Wasserknoten', 2, P, 2,
       'Verbindet flaches Schlauchband zu einer Schlinge, zum Beispiel für die Slackline oder am Baum.',
       'Kann mit der Zeit rutschen: Enden mindestens 10 cm lang lassen und vor jeder Benutzung prüfen.',
       ('In das erste Band locker einen Überhandknoten legen.', b, [None, 0], False),
       ('Das zweite Band von der anderen Seite genau am ersten entlangführen.', b, [None, q * .5], False),
       ('Weiter folgen, bis es ganz durch den Knoten läuft. Die Bänder liegen flach.', b, NV, False),
       ('Alle vier Enden festziehen.', b, NV, True))

b = f.halber_schlag()
knoten('Halber Schlag', 'Halbschlag', 3, P | F, 1,
       'Führt lange Gegenstände beim Hochziehen, damit sie gerade hängen. Ein Baustein für viele andere Knoten.',
       'Hält allein nicht. Immer nur zusammen mit einem anderen Knoten benutzen.',
       ('Das Seil vorn über die Stange und hinten herum wieder nach oben führen.', b, [8.4], False),
       ('Das Ende unter dem eigenen Seil durchstecken.', b, NV, False),
       ('Festziehen. Das stehende Seil klemmt das Ende auf der Stange fest.', b, NV, True))

a, g, m = f.augen_legen(), f.augen_gestapelt(True), f.mastwurf()
knoten('Mastwurf gelegt', 'Webeleinstek, Achterschlinge', 3, P | F, 2,
       'Schnellste Befestigung, wenn man sie über das Ende streifen kann: Strahlrohr, Pfosten, Karabiner.',
       'Mit einem Spierenstich sichern. Dreht sich die Stange, kann er sich lösen.',
       ('Ein Auge legen. Das weiterlaufende Seil liegt oben.', a, [a.n], False),
       ('Daneben ein zweites, genau gleiches Auge legen.', a, NV, False),
       ('Das zweite Auge hinter das erste schieben.', f.augen_gestapelt(), NV, False),
       ('Beide Augen zusammen über den Pfosten streifen (hier von oben gesehen).', g, NV, False),
       ('Festziehen. Von der Seite: Ein Schrägstrich liegt über zwei gleichlaufenden Strängen.', m, NV, True))

b = f.mastwurf()
knoten('Mastwurf gestochen', 'Webeleinstek', 3, P | F, 2,
       'Derselbe Knoten für Bäume und Geländer, über die man nichts streifen kann. Anfang und Ende vieler Bünde.',
       'Mit einem Spierenstich sichern. Dreht sich die Stange, kann er sich lösen.',
       ('Das Seil vorn über die Stange und hinten herum wieder nach oben führen.', b, [9.2], False),
       ('Schräg über den ersten Strang legen und noch einmal nach hinten führen.', b, [13.6], False),
       ('Oben hervorholen und unter dem Schrägstrich durchstecken.', b, NV, False),
       ('An beiden Seiten festziehen, dann mit einem Spierenstich sichern.', b, NV, True))

b = f.zimmermann()
knoten('Zimmermannsschlag', 'Zimmermannsstek, Balkenstek', 3, P | F, 2,
       'Zieht Balken und Stämme und beginnt den Diagonalbund. Je stärker der Zug, desto fester hält er.',
       'Mindestens drei volle Törns. Hält nur unter Zug; ohne Last fällt er auf.',
       ('Das Seil hinter dem Holz herum und vorn wieder nach oben führen.', b, [9.6], False),
       ('Das Ende um das stehende Seil herumlegen.', b, [16], False),
       ('Mindestens dreimal um den eigenen Strang wickeln.', b, NV, False),
       ('Am stehenden Seil ziehen. Die Törns müssen am Holz anliegen.', b, NV, True))

b = f.ankerstich()
knoten('Doppelter Ankerstich', 'Ankerstich', 3, P | F, 1,
       'Hängt eine Schlinge oder ein doppeltes Seil an Ring, Stange oder Gerät.',
       'Beide Seilteile gleich belasten. Bei Zug an nur einem Seil rutscht er.',
       ('Eine Bucht von vorn über die Stange legen und hinten herunterhängen lassen.', f.anker_bucht(), NV, False),
       ('Die Bucht nach vorn holen und beide Seilteile hindurchziehen.', b, NV, False),
       ('An beiden Seilteilen gleichmäßig festziehen.', b, NV, True))

b = f.rundtoern()
knoten('Zwei halbe Schläge', 'Rundtörn mit zwei halben Schlägen', 3, P, 2,
       'Sehr sicher an Baum, Ring oder Geländer: für Abspannungen, Hängematte und Boot. Lässt sich auch unter Zug lösen.',
       'Beide halben Schläge gehen in dieselbe Richtung und sehen am Seil aus wie ein Mastwurf.',
       ('Das Seil zweimal um die Stange legen. Die Törns halten schon den größten Teil der Last.', b, [16.3], False),
       ('Mit dem Ende einen halben Schlag um das stehende Seil machen.', b, [27.4], False),
       ('Einen zweiten halben Schlag in derselben Richtung danebensetzen.', b, NV, False),
       ('Beide Schläge an die Stange schieben und festziehen.', b, NV, True))

b = f.halbmastwurf()
knoten('Halbmastwurf', 'HMS-Knoten', 4, F, 3,
       'Bremsknoten zum Halten, Ablassen und zur Selbstrettung. Das Seil läuft gebremst durch den Karabiner.',
       'Das Bremsseil nie loslassen. HMS-Karabiner verwenden und verriegeln. Nur nach Ausbildung und unter Aufsicht einsetzen.',
       ('Das Seil von vorn über den Karabiner legen und dahinter herunterführen.', b, [8.4], False),
       ('Vorn quer über das Lastseil legen.', b, [10.6], False),
       ('Hinter dem Karabiner hoch und vorn darüber wieder herunter. Dieser Strang liegt über dem Querstrang.', b, NV, False),
       ('Schneller gelegt: zwei gleiche Augen wie beim Mastwurf, aber wie ein Buch zusammenklappen und einhängen. '
        'Beim Wechsel der Zugrichtung schlägt er um.', b, NV, True))

knoten('Prusikknoten', 'Prusik', 4, P, 3,
       'Klemmt an einem dickeren Seil, sobald man daran zieht, und lässt sich ohne Last verschieben.',
       'Die Schnur muss deutlich dünner sein als das Seil. Nasse oder vereiste Seile halten schlechter: mehr Windungen machen.',
       ('Eine geschlossene Schlinge um das Seil legen und durch sich selbst ziehen.', f.prusik(1), NV, False),
       ('Noch einmal herum und durch die Schlinge ziehen.', f.prusik(2), NV, False),
       ('Ein drittes Mal. Alle Windungen liegen sauber nebeneinander.', f.prusik(3), NV, False),
       ('Festziehen und probeweise belasten: Er darf nicht rutschen.', f.prusik(3), NV, True))

b = f.zeltspanner()
knoten('Zeltspannknoten', 'verstellbare Schlaufe, Spannerknoten', 4, P, 3,
       'Schlaufe um den Hering, mit der sich die Zeltleine nachspannen lässt: schieben zum Spannen, unter Zug hält er.',
       'Auf glatten Leinen eine Windung mehr machen. Nach Regen nachspannen.',
       ('Die Leine um den Hering legen und das Ende zurückführen.', b, [9.4], False),
       ('Das Ende innerhalb der Schlaufe zweimal schräg um die gespannte Leine wickeln.', b, [29], False),
       ('Außerhalb der Schlaufe noch einmal herum und unter dem letzten Schrägstrang durch.', b, NV, False),
       ('Festziehen. Zum Spannen den Knoten vom Hering wegschieben.', b, NV, True))

b = f.kreuzbund()
M = b.marks
knoten('Kreuzbund', '', 5, P, 3,
       'Verbindet zwei Stangen im rechten Winkel: für Lagertisch, Bank, Mast und Kohtenkreuz.',
       'Jede Runde fest anziehen. Vor dem Betreten eines Baus prüfen lassen, ob alle Bünde fest sind.',
       ('Einen Mastwurf an die senkrechte Stange machen, dicht unter das Querholz.', b, [M[0] - 3], False),
       ('Vorn über das Querholz, hinter der senkrechten Stange herum, wieder vorn über das Querholz und hinten zurück.',
        b, [M[1] - 1], False),
       ('So drei Runden legen, jede neben der vorigen.', b, [M[3] - 1], False),
       ('Zwei Würgeschläge zwischen den Hölzern um den Bund legen und sehr fest anziehen.', b, [M[5] - 1], False),
       ('Mit einem Mastwurf am Querholz enden.', b, NV, False))

b = f.diagonalbund()
M = b.marks
knoten('Diagonalbund', '', 5, P, 3,
       'Verbindet Stangen, die sich schräg kreuzen und auseinanderfedern: Streben an Türmen und Toren.',
       'Erst mit dem Zimmermannsschlag die Stangen fest zusammenziehen, sonst wird der Bund locker.',
       ('Mit einem Zimmermannsschlag um beide Stangen beginnen (nicht gezeichnet), dann drei Runden senkrecht um das Kreuz.',
        b, [M[0] - 1], False),
       ('Die Richtung wechseln und drei Runden waagerecht darüberlegen.', b, NV, False),
       ('Zwei Würgeschläge zwischen den Stangen anziehen und mit einem Mastwurf an einer Stange enden.', b, NV, False))

b = f.parallelbund()
M = b.marks
knoten('Parallelbund', 'Längsbund', 5, P, 2,
       'Verlängert Stangen: Fahnenmast, Bannermast. Zwei Bünde mit Abstand halten besser als ein langer.',
       'Die Stangen müssen sich weit genug überlappen. Bei Masten immer mindestens zwei Bünde setzen.',
       ('Mit einem Mastwurf um beide Stangen beginnen (nicht gezeichnet) und eng nebeneinander wickeln.', b, [M[2]], False),
       ('Sieben bis zehn Windungen machen, jede fest anziehen.', b, [M[6]], False),
       ('Zwei Würgeschläge zwischen den Stangen um alle Windungen legen.', b, NV, False),
       ('Fest anziehen und mit einem Mastwurf an einer Stange enden.', b, NV, False))
