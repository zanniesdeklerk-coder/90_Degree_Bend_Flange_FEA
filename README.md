# 90_Degree_Bend_Flange_FEA
An exploratory FreeCAD FEM project testing boundary constraints, loads, meshing, and static stress analysis on a 90° L-bracket.
# FreeCAD 90° L-Bracket FEM Analysis

## Overview
This repository is an exploratory project focused on learning and testing the Finite Element Method (FEM) workflow in FreeCAD. Using a 90° L-shaped bracket as a test geometry, I practiced setting up boundary conditions, applying structural loads, generating meshes, and interpreting stress and displacement results.

## Objectives
* **3D Modeling:** Build a clean 90° L-bracket solid geometry in FreeCAD (via the Part/PartDesign workbench or Python scripting).
* **Boundary Conditions & Loads:** Experiment with fixed support constraints on one face/flange and apply mechanical loads to the opposing end.
* **Meshing & Solving:** Generate a finite element mesh (Netgen/Gmsh) and run static structural simulations using the CalculiX solver.
* **Result Inspection:** Evaluate Von Mises stress concentrations—particularly around the inner 90° corner bend—and observe total displacement under load.

## Workflow & Setup
1. **Geometry Creation:** Constructed a 90° L-shape structural bracket with mounting flanges.
2. **Material Assignment:** Assigned standard structural material properties (e.g., CalculiX Steel) to the solid body.
3. **Constraints & Loads:** 
   * Applied a **Fixed Constraint** to anchor one end of the bracket.
   * Applied a **Force Load** to the opposite end to induce bending stress across the 90° junction.
4. **Mesh & Analysis:** Generated a 3D tetrahedral mesh and solved for static stress and deformation.

## Key Observations
* **Stress Concentration:** As expected in structural mechanics, peak Von Mises stress localized along the inner 90° corner radius/junction where bending moments are highest.
* **Deformation:** Maximum displacement occurred at the free loaded tip of the bracket, validating the boundary constraint setup.

## Repository Structure
```text
├── models/
│   └── l_bracket_90deg.FCStd    # FreeCAD project file with FEM analysis container
├── scripts/
│   └── generate_l_bracket.py    # (Optional) Python macro used to generate the base geometry
├── images/
│   └── von_mises_stress.png     # Screenshot of the FEM stress/displacement results
└── README.md
```

## Tools Used
* **FreeCAD** (Part Design & FEM Workbenches)
* **CalculiX** (FEA Solver)
* **Gmsh / Netgen** (Mesh Generation)
* **Python** (FreeCAD macro scripting)
