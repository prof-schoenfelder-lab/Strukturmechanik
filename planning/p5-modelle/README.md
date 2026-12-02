# Praktikum 5: Modelle (Entwurf)

Arbeitsordner für die Modelle, die dem Entwurf von Praktikum 5 noch fehlen. Nichts hier wird ausgeliefert.

Seit 30.11.2026 baut Praktikum 5 auf einem Beispiel auf: Rohr mit verschraubtem Längsflansch, Viertelmodell mit einer Schraube M10, in Stufen zum Ausprobieren. Die Seiten unter `docs/P5_Baugruppen_Auswertung/` sind seit 30.11. darauf umgebaut.

- `Pool_Arbeitsblatt.md` und `.pdf`: Ablauf für den Pool (03.12.2026) mit allen Tabellen zum Eintragen und den Klickwegen, die zu prüfen sind
- `p5_grundmodell_mechanical.py`: Skript für Mechanical (`Automation → Scripting`): Named Selections, Netz, Symmetrie, Lager, Innendruck, Kontakte benennen; darf mehrfach laufen
- `Modelle_und_Sollwerte.md`: Liste mit Schritten und Tabellen für ANSYS (Teil A Kragarm, Teil B Flanschrohr, Teil C langes Rohr für das Beulen)
- `Flanschrohr_Viertel.step`: Geometrie Flanschrohr, drei Körper, Maße in mm, Rohrachse = z, Trennfuge y = 0, Symmetrieebenen x = 0 und z = 0
- `P5_Flanschrohr_Viertel.png`: Skizze mit Maßen
- `Schraube_M10.step`: Geometrie des früheren Platten-Beispiels (entfällt, bleibt zum Nachsehen)
- `Bericht.md` (entsteht beim Bauen der Modelle): Werte, Abweichungen der Klickwege, offene Fragen

Archive nach dem Rechnen in ANSYS 2025 R2 (Ordner `assets/` der neuen Seiten folgen mit dem Umbau):

| Modell | Archiv |
|---|---|
| Flanschrohr, Stand Stufe 0a | `Flanschrohr.wbpz` |
| langes Rohr für das Beulen | `Rohr_lang.wbpz` |
| Kragarm aus Praktikum 4 (ESZ Übung 2), Zusatzübung | `docs/P5_Baugruppen_Auswertung/03_Auswertung/assets/Uebung-02.wbpz` |
