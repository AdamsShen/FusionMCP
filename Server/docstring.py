"""
Docstrings for MCP Server tools.
This module contains documentation strings for various Fusion 360 operations.
"""

DOCSTRINGS = {
    "draw_lines": """
    Zeichne Linien in Fusion 360
    Du kannst die Punkte als Liste von Listen übergeben
    Beispiel: [[0,0,0],[5,0,0],[5,5,5],[0,5,5],[0,0,0]]
    Es ist essenziell, dass du die Z-Koordinate angibst, auch wenn sie 0 ist
    Wenn nicht explizit danach gefragt ist mache es so, dass die Linien nach oben zeigen
    Du kannst die Ebene als String übergeben
    Beispiel: "XY", "YZ", "XZ"
    """,
    
    "extrude_thin": """
    Du kannst die Dicke der Wand als Float übergeben
    Du kannst schöne Hohlkörper damit erstellen
    :param thickness: Die Dicke der Wand in mm
    :param distance: Die Extrusionsdistanz in mm
    """,
    
    "cut_extrude": """
    Du kannst die Tiefe des Schnitts als Float übergeben
    :param depth: Die Tiefe des Schnitts in mm
    depth muss negativ sein ganz wichtig!
    """,
    
    "revolve": """
    Sobald du dieses tool aufrufst wird der nutzer gebeten in Fusion ein profil
    auszuwählen und dann eine Achse.
    Wir übergeben den Winkel als Float
    :param angle: Der Rotationswinkel in Grad
    """,
    
    "draw_arc": """
    Zeichne einen Bogen in Fusion 360
    Du kannst die Punkte als Liste von Listen übergeben
    Beispiel: point1 = [0,0,0], point2 = [5,5,5], point3 = [10,0,0]
    Du kannst die Ebene als String übergeben
    Es wird eine Linie von point1 zu point3 gezeichnet die durch point2 geht also musst du nicht extra eine Linie zeichnen
    Beispiel: "XY", "YZ", "XZ"
    :param point1: Startpunkt des Bogens [x, y, z]
    :param point2: Mittelpunkt des Bogens [x, y, z]
    :param point3: Endpunkt des Bogens [x, y, z]
    :param plane: Die Arbeitsebene ("XY", "YZ", oder "XZ")
    """,
    
    "draw_one_line": """
    Zeichne eine Linie in Fusion 360
    Du kannst die Koordinaten als Float übergeben
    Beispiel: x1 = 0.0, y1 = 0.0, z1 = 0.0, x2 = 10.0, y2 = 10.0, z2 = 10.0
    Du kannst die Ebene als String übergeben
    Beispiel: "XY", "YZ", "XZ"
    :param x1: X-Koordinate des Startpunkts
    :param y1: Y-Koordinate des Startpunkts
    :param z1: Z-Koordinate des Startpunkts
    :param x2: X-Koordinate des Endpunkts
    :param y2: Y-Koordinate des Endpunkts
    :param z2: Z-Koordinate des Endpunkts
    :param plane: Die Arbeitsebene ("XY", "YZ", oder "XZ")
    """,
    
    "circular_pattern": """
    Du kannst ein Circular Pattern (Kreismuster) erstellen um Objekte kreisförmig um eine Achse zu verteilen.
    Du übergibst die Anzahl der Kopien als Float, die Achse als String ("X", "Y" oder "Z") und die Ebene als String ("XY", "YZ" oder "XZ").
    
    Die Achse gibt an, um welche Achse rotiert wird.
    Die Ebene gibt an, in welcher Ebene das Muster verteilt wird.
    
    Beispiel: 
    - quantity: 6.0 erstellt 6 Kopien gleichmäßig um 360° verteilt
    - axis: "Z" rotiert um die Z-Achse
    - plane: "XY" verteilt die Objekte in der XY-Ebene
    
    Das Feature wird auf das zuletzt erstellte/ausgewählte Objekt angewendet.
    Typische Anwendungen: Schraubenlöcher in Kreisform, Zahnrad-Zähne, Lüftungsgitter, dekorative Muster.
    :param plane: Die Arbeitsebene ("XY", "YZ", oder "XZ")
    :param quantity: Die Anzahl der Kopien
    :param axis: Die Rotationsachse ("X", "Y", oder "Z")
    """,
    
    "draw2Dcircle": """
    Zeichne einen Kreis in Fusion 360
    Du kannst den Radius als Float übergeben
    Du kannst die Koordinaten als Float übergeben
    Du kannst die Ebene als String übergeben
    Beispiel: "XY", "YZ", "XZ"

    KRITISCH - Welche Koordinate für "nach oben":
    - XY-Ebene: z erhöhen = nach oben
    - YZ-Ebene: x erhöhen = nach oben  
    - XZ-Ebene: y erhöhen = nach oben

    Gib immer JSON SO:
    {
        "radius":5,
        "x":0,
        "y":0,
        "z":0,
        "plane":"XY"
    }
    :param radius: Der Radius des Kreises in mm
    :param x: X-Koordinate des Mittelpunkts
    :param y: Y-Koordinate des Mittelpunkts
    :param z: Z-Koordinate des Mittelpunkts
    :param plane: Die Arbeitsebene ("XY", "YZ", oder "XZ")
    """,
    
    "loft": """
    Du kannst eine Loft Funktion in Fusion 360 erstellen
    Du übergibst die Anzahl der Sketches die du für die Loft benutzt hast als Integer
    Die Sketches müssen in der richtigen Reihenfolge erstellt worden sein
    Also zuerst Sketch 1 dann Sketch 2 dann Sketch 3 usw.
    :param sketchcount: Die Anzahl der Sketches für die Loft-Operation
    """
}

