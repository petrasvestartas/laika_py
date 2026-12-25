# Open CASCADE Technology derivatives

These files follow the structure and algorithms of Open CASCADE Technology, written anew in laika_py's own types; no Open CASCADE source, header or library is copied, included or linked.

Copyright (c) 1999-2026 OPEN CASCADE SAS. Licensed under the GNU Lesser General Public License version 2.1 with the Open CASCADE exception.

- src/laika_py/brep.py: TopoDS_Shape, TopoDS_TWire, TopoDS_TShell, TopoDS_TSolid, BRep_TVertex, BRep_TEdge, BRep_TFace, BRep_CurveOnSurface (the shape tables and their links), BRep_Tool (IsClosed, CurveOnSurface), BRepBuilderAPI_Sewing and MakeSolid (free faces joined into shells and solids)
- src/laika_py/nurbscurve.py, src/laika_py/nurbsknot.py: BuildTangents (end tangents of an interpolated cubic, `CurveInterpStyle.Occt`); curves from distinct knots and multiplicities
- src/laika_py/nurbssurface.py: surfaces from distinct knots and multiplicities
