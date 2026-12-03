import FreeCAD as App
import Part


def create_gusseted_bracket():
    doc = App.ActiveDocument
    if doc is None:
        doc = App.newDocument("Gusseted_Bracket_FEM")

    # ==========================================
    # 1. PARAMETRIC DIMENSIONS (in mm)
    # ==========================================
    width = 100.0  # Total width of the bracket (Y-axis)
    base_length = 100.0  # Length of the horizontal base plate (X-axis)
    wall_height = 100.0  # Height of the vertical wall plate (Z-axis)
    thickness = 10.0  # Plate thickness

    rib_thickness = 10.0  # Thickness of the center triangular support rib
    rib_size = 60.0  # How far the rib extends along the inner faces

    hole_radius = 5.0  # Radius of the 4 mounting holes (M10 clearance)
    hole_edge_offset = 25.0  # Distance from the outer edges to hole centers

    # ==========================================
    # 2. CREATE BASE & VERTICAL PLATES
    # ==========================================
    # Horizontal Base Plate (lies on XY plane)
    base_plate = Part.makeBox(base_length, width, thickness, App.Vector(0, 0, 0))

    # Vertical Wall Plate (rises along Z axis at X = 0)
    vertical_plate = Part.makeBox(thickness, width, wall_height, App.Vector(0, 0, 0))

    # Fuse plates into an L-shape
    l_bracket = base_plate.fuse(vertical_plate)

    # ==========================================
    # 3. CREATE INNER CENTER SUPPORT RIB (GUSSET)
    # ==========================================
    # Define triangle vertices on the inner corner (X = thickness, Z = thickness)
    y_start = (width / 2.0) - (rib_thickness / 2.0)

    p1 = App.Vector(thickness, y_start, thickness)
    p2 = App.Vector(thickness + rib_size, y_start, thickness)
    p3 = App.Vector(thickness, y_start, thickness + rib_size)

    # Build triangular wire, face, and extrude along Y
    rib_wire = Part.makePolygon([p1, p2, p3, p1])
    rib_face = Part.Face(rib_wire)
    rib_solid = rib_face.extrude(App.Vector(0, rib_thickness, 0))

    # Fuse rib to the L-bracket
    bracket_with_rib = l_bracket.fuse(rib_solid)

    # ==========================================
    # 4. CUT 4 MOUNTING HOLES (2 PER PLATE)
    # ==========================================
    holes = []

    # 2 Holes on the Horizontal Base Plate (drilled along Z-axis)
    base_x = base_length - hole_edge_offset
    base_y1 = hole_edge_offset
    base_y2 = width - hole_edge_offset

    holes.append(Part.makeCylinder(hole_radius, thickness * 2, App.Vector(base_x, base_y1, -1), App.Vector(0, 0, 1)))
    holes.append(Part.makeCylinder(hole_radius, thickness * 2, App.Vector(base_x, base_y2, -1), App.Vector(0, 0, 1)))

    # 2 Holes on the Vertical Wall Plate (drilled along X-axis)
    wall_z = wall_height - hole_edge_offset
    wall_y1 = hole_edge_offset
    wall_y2 = width - hole_edge_offset

    holes.append(Part.makeCylinder(hole_radius, thickness * 2, App.Vector(-1, wall_y1, wall_z), App.Vector(1, 0, 0)))
    holes.append(Part.makeCylinder(hole_radius, thickness * 2, App.Vector(-1, wall_y2, wall_z), App.Vector(1, 0, 0)))

    # Subtract all 4 holes from the main solid
    final_shape = bracket_with_rib
    for hole in holes:
        final_shape = final_shape.cut(hole)

    # Clean up internal seams from boolean operations (crucial for clean FEM meshing)
    final_shape = final_shape.removeSplitter()

    # ==========================================
    # 5. ADD TO FREECAD DOCUMENT
    # ==========================================
    part_obj = doc.addObject("Part::Feature", "Gusseted_90Deg_Bracket")
    part_obj.Shape = final_shape

    doc.recompute()

    # Adjust viewport to fit the new model
    if App.GuiUp:
        import FreeCADGui as Gui
        Gui.ActiveDocument.ActiveView.viewAxonometric()
        Gui.SendMsgToActiveView("ViewFit")


if __name__ == "__main__":
    create_gusseted_bracket()
