# -*- coding: utf-8 -*-
# Praktikum 5, Flanschrohr-Viertel: Grundmodell in ANSYS Mechanical aufsetzen (Stand 02.12.2026, ungetestet).
#
# Aufruf: Mechanical, Reiter Automation -> Scripting, Datei oeffnen, Run.
# Darf beliebig oft laufen: loescht zuerst alles, was es frueher angelegt hat (Namen beginnen mit "P5 ").
# Legt an, was im Archiv fuer die Studierenden "gegeben" ist:
#   Named Selections, Netz 2 mm, Symmetrie x = 0 und z = 0, Lager y = 0 am Eckpunkt x = 0, y = -50, z = 0
#   (untere Halbschale; ein Punkt legt nur die Lage in y fest, Felix 02.12.),
#   Innendruck 4 MPa; benennt die Kontakte nach den Koerpern und listet sie auf.
# Was die Studierenden klicken (Kontaktarten, Vorspannung, Beam, Werkstoff), legt es NICHT an.
# Jeder Block laeuft fuer sich; scheitert einer, steht im Ausgabefenster, was von Hand zu tun ist.
#
# Geometrie (mm): Rohrachse z, Fuge y = 0, Viertel x >= 0, z 0..100, Rohr 100 x 4,
# Flansch 8 dick bis x = 85, Schraube M10 bei x = 67,5, z = 50 (Flanschrohr_Viertel.step).

TOL = 0.05     # mm
P = "P5 "

model = ExtAPI.DataModel.Project.Model
analyse = model.Analyses[0]
geo = ExtAPI.DataModel.GeoData
log = []


def melde(text):
    log.append(text)
    print(text)


# ---- Einheiten: GeoData liefert je nach Einstellung m oder mm -----------------------------------------------
alle_koerper = [b for a in geo.Assemblies for p in a.Parts for b in p.Bodies]
groesste = max(abs(c) for b in alle_koerper for f in b.Faces for c in f.Centroid)
S = 1000.0 if groesste < 1.0 else 1.0          # Faktor auf mm


def pkt(v):
    return (v.X * S, v.Y * S, v.Z * S)


def ecken(f):
    return [pkt(v) for v in f.Vertices]


def mitte(f):
    return tuple(c * S for c in f.Centroid)


def ist_eben(f):
    return "Plane" in str(f.SurfaceType)


def ist_zylinder(f):
    return "Cylinder" in str(f.SurfaceType)


# ---- Koerper erkennen ----------------------------------------------------------------------------------------
koerper = sorted(alle_koerper, key=lambda b: b.Volume)
schraube = koerper[0]
schalen = koerper[1:]
oben = [b for b in schalen if sum(mitte(f)[1] for f in b.Faces) > 0][0]
unten = [b for b in schalen if b is not oben][0]
melde("Koerper: %d (Schraube, obere und untere Halbschale erkannt), Einheitenfaktor %g" % (len(alle_koerper), S))
koerper_von = {}
for b in alle_koerper:
    for f in b.Faces:
        koerper_von[f.Id] = b


# ---- Flaechen suchen -----------------------------------------------------------------------------------------
def flaechen(koerperliste, bedingung):
    return [f.Id for b in koerperliste for f in b.Faces if bedingung(f)]


def alle_ecken(f, test):
    e = ecken(f)
    return len(e) > 0 and all(test(p) for p in e)


def r_achse(p):
    return (p[0] ** 2 + p[1] ** 2) ** 0.5


def r_schraube(p):
    return ((p[0] - 67.5) ** 2 + (p[2] - 50.0) ** 2) ** 0.5


sym_x = flaechen(schalen, lambda f: ist_eben(f) and alle_ecken(f, lambda p: abs(p[0]) < TOL))
sym_z = flaechen(schalen, lambda f: ist_eben(f) and alle_ecken(f, lambda p: abs(p[2]) < TOL))
lager = [v.Id for v in unten.Vertices if all(abs(a - b) < TOL for a, b in zip(pkt(v), (0.0, -50.0, 0.0)))]
innen = flaechen(schalen, lambda f: ist_zylinder(f) and alle_ecken(f, lambda p: abs(r_achse(p) - 46.0) < TOL))
schaft = flaechen([schraube], lambda f: ist_zylinder(f) and alle_ecken(f, lambda p: abs(r_schraube(p) - 5.0) < TOL))
ring_oben = flaechen([oben], lambda f: ist_eben(f) and alle_ecken(f, lambda p: abs(p[1] - 8.0) < TOL and 5.5 - TOL < r_schraube(p) < 8.0 + TOL))
ring_unten = flaechen([unten], lambda f: ist_eben(f) and alle_ecken(f, lambda p: abs(p[1] + 8.0) < TOL and 5.5 - TOL < r_schraube(p) < 8.0 + TOL))
fuge = flaechen(schalen, lambda f: ist_eben(f) and alle_ecken(f, lambda p: abs(p[1]) < TOL))

SOLL = [("Symmetrie x", sym_x, 2), ("Symmetrie z", sym_z, 2), ("Lager y Punkt", lager, 1), ("Innenflaeche", innen, 2),
        ("Schaft", schaft, 1), ("Ring Kopf", ring_oben, 1), ("Ring Mutter", ring_unten, 1)]


# ---- Aufraeumen: frueher angelegte Objekte loeschen ------------------------------------------------------------
for kat in ("NamedSelection", "SymmetryRegion", "Symmetry", "Displacement", "Pressure", "FrictionlessSupport"):
    try:
        for o in list(model.GetChildren(getattr(DataModelObjectCategory, kat), True)):
            if o.Name.startswith(P):
                o.Delete()
    except Exception as e:
        melde("Aufraeumen %s: %s" % (kat, e))


def auswahl(ids):
    s = ExtAPI.SelectionManager.CreateSelectionInfo(SelectionTypeEnum.GeometryEntities)
    s.Ids = ids
    return s


# ---- Named Selections -----------------------------------------------------------------------------------------
for name, ids, n_min in SOLL + [("Fuge", fuge, 0)]:
    if len(ids) < n_min or not ids:
        if n_min:
            melde("FEHLT Named Selection %s: %d Flaechen gefunden, erwartet mindestens %d -> von Hand anlegen" % (name, len(ids), n_min))
        continue
    try:
        ns = model.AddNamedSelection()
        ns.Name = P + name
        ns.Location = auswahl(ids)
        melde("Named Selection %s: %d Flaechen" % (P + name, len(ids)))
    except Exception as e:
        melde("FEHLT Named Selection %s: %s" % (name, e))


# ---- Netz -----------------------------------------------------------------------------------------------------
try:
    model.Mesh.ElementSize = Quantity("2 [mm]")
    melde("Netz: Element Size 2 mm")
except Exception as e:
    melde("FEHLT Netz 2 mm von Hand: %s" % e)


# ---- Symmetrie, sonst reibungsfreie Lagerung mit gleicher Wirkung ------------------------------------------------
for name, ids, achse in (("Symmetrie x", sym_x, "XAxis"), ("Symmetrie z", sym_z, "ZAxis")):
    if not ids:
        continue
    try:
        sym = [o for o in model.GetChildren(DataModelObjectCategory.Symmetry, True)]
        sym = sym[0] if sym else model.AddSymmetry()
        reg = sym.AddSymmetryRegion()
        reg.Name = P + name
        reg.Location = auswahl(ids)
        reg.SymmetryNormal = getattr(SymmetryNormalType, achse)
        melde("Symmetry Region %s, Normale %s" % (name, achse))
    except Exception as e:
        try:
            fs = analyse.AddFrictionlessSupport()
            fs.Name = P + name
            fs.Location = auswahl(ids)
            melde("Symmetrie %s als Frictionless Support (Symmetry ging nicht: %s)" % (name, e))
        except Exception as e2:
            melde("FEHLT %s von Hand: %s" % (name, e2))


# ---- Lager y = 0 ---------------------------------------------------------------------------------------------------
try:
    d = analyse.AddDisplacement()
    d.Name = P + "Lager y = 0"
    d.Location = auswahl(lager)
    d.YComponent.Output.DiscreteValues = [Quantity("0 [mm]")]
    melde("Displacement y = 0 am Eckpunkt x = 0, y = -50, z = 0 der unteren Halbschale (x, z frei)")
except Exception as e:
    melde("FEHLT Lager y = 0 von Hand (Displacement am Eckpunkt x = 0, y = -50, z = 0, nur Y = 0): %s" % e)


# ---- Innendruck ------------------------------------------------------------------------------------------------------
try:
    p = analyse.AddPressure()
    p.Name = P + "Innendruck"
    p.Location = auswahl(innen)
    p.Magnitude.Output.DiscreteValues = [Quantity("4 [MPa]")]
    melde("Pressure 4 MPa auf den Innenflaechen")
except Exception as e:
    melde("FEHLT Innendruck von Hand: %s" % e)


# ---- Kontakte benennen und auflisten -----------------------------------------------------------------------------------
def rolle(cr):
    ids = list(cr.SourceLocation.Ids) + list(cr.TargetLocation.Ids)
    ks = set(koerper_von[i] for i in ids if i in koerper_von)
    zyl = any(ist_zylinder(f) for b in ks for f in b.Faces if f.Id in ids)
    if schraube not in ks:
        return "Fuge Flansch an Flansch"
    if zyl:
        return "Schaft an Bohrung" + (" oben" if oben in ks else " unten")
    return "Kopf an Flansch" if oben in ks else "Mutter an Flansch"


try:
    kontakte = list(model.GetChildren(DataModelObjectCategory.ContactRegion, True))
    melde("Kontakte: %d" % len(kontakte))
    for cr in kontakte:
        try:
            cr.Name = rolle(cr)
        except Exception as e:
            melde("  Kontakt %s nicht zugeordnet: %s" % (cr.Name, e))
        melde("  %s: %s" % (cr.Name, cr.ContactType))
except Exception as e:
    melde("Kontakte nicht lesbar: %s" % e)

melde("Fertig. Bitte die Zeilen mit FEHLT von Hand nachholen.")
