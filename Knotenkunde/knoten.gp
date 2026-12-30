##############################################################################
#
#  PROJEKT:   Knotenkunde 1.0.5 fuer FreeGEOS
#  DATEI:     knoten.gp -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     knoten.app
longname "Knotenkunde"

# Kennung KNOT mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "KNOT"
tokenid    16506

type   appl, process, single
class  KProcessClass
appobj KApp

heapspace 5000
stack     5000

library geos
library ui
library ansic
library spool

resource AppResource  ui-object
resource Interface    ui-object
resource PrintUI      ui-object
# Die Anzeige laeuft im UI-Thread
resource Content      ui-object
resource ICONRESOURCE ui-object
resource StringsUI    lmem read-only shared
# je Knoten ein Block; dauernd gesperrt ist nur der gewaehlte
resource Knot0        lmem read-only shared
resource Knot1        lmem read-only shared
resource Knot2        lmem read-only shared
resource Knot3        lmem read-only shared
resource Knot4        lmem read-only shared
resource Knot5        lmem read-only shared
resource Knot6        lmem read-only shared
resource Knot7        lmem read-only shared
resource Knot8        lmem read-only shared
resource Knot9        lmem read-only shared
resource Knot10       lmem read-only shared
resource Knot11       lmem read-only shared
resource Knot12       lmem read-only shared
resource Knot13       lmem read-only shared
resource Knot14       lmem read-only shared
resource Knot15       lmem read-only shared
resource Knot16       lmem read-only shared
resource Knot17       lmem read-only shared
resource Knot18       lmem read-only shared
resource Knot19       lmem read-only shared
resource Knot20       lmem read-only shared
resource Knot21       lmem read-only shared
resource Knot22       lmem read-only shared
resource Knot23       lmem read-only shared
resource DrawCode     code read-only shared
resource PageCode     code read-only shared
resource PrintCode    code read-only shared
resource LogicCode    code read-only shared

export KContentClass
export KPanelClass
