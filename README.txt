CLANNOS   /   SAN FRANCISCO                                  BLENDER 4.5+
Survey edition 2023                                  18 Dec 2026

START HERE

Extract one or more regional ZIPs into the same folder. All packs share
identical copies of the original quick start, the licence, the district index and the
import helper. Merge the districts folders. Keep the GLB names unchanged.

Import the Market Street Starter Block and regional packs separately.
The block overlaps sf_-1_-1, sf_-1_0, sf_0_-1 and sf_0_0. The two editions
have 0/39 shared native roof IDs, so matching IDs cannot remove duplicates.
To combine them, deduplicate with Expand My World in Clannos Blender Bridge.

Use Blender 4.5 or later in Object Mode. The certified baseline is 4.5 LTS.
Blender 5.x is allowed but has not been tested here.
In the Scripting workspace, open
import_full_sf_clannos.py and click Run Script. Select DISTRICTS.json.
Choose one district, an installed quadrant or all installed districts.
The helper verifies each selected file and skips districts already loaded
by the helper. The File > Import command stays available for this session.
The helper uses Blender's bundled glTF importer and requires no downloads.

Try sf_0_0 at Market Street, sf_-1_3 near Telegraph Hill, sf_-7_-6 on the
central hills, sf_-14_-5 near the park or sf_-1_-7 in the southeast.
Use Home to frame all objects, or select a district mesh and press Numpad .
to frame it. After import the helper raises the viewport Clip End to at
least 30000 m. For manual GLB imports, set this under View in the sidebar.

An individual GLB also opens through Blender's standard glTF importer.
Keep its original translation. The helper organises editable mesh objects
into measured terrain and inferred building collections. In Edit Mode, hover
over a shell and press L to select the linked solid. Use P > Selection to
separate it. A district with zero accepted roofs has an empty building layer.

WHAT THE FILES COVER

556 of the original 579 scheduled addresses have measured terrain. Of those,
453 contain all 16,384 terrain squares and 103 contain partial coverage.
The remaining 23 addresses lie outside the survey tile index. Their IDs are
listed in DISTRICTS.json under excluded. Missing ground stays open. The grid
is a delivery schedule, not an administrative boundary or coastal land mask.
No other survey, base map, street layer or water plane fills the gaps.

518 exported districts contain accepted inferred roofs. 38 contain none.
Zero accepted roofs does not establish that an area is uninhabited or water.
92,778 inferred roof components produce 99,517 independently closed solids.
A roof split across districts shares an ID, base and roof level. The two
closed cut faces meet at the district boundary. The meshes include internal
cut walls if you later fuse districts. Counts refer to lidar roof masses.
They are unsuitable as a building census or as safety-critical ground truth.

COORDINATES

One Blender unit is one metre. X points east, Y north and Z up. The local
WGS84 topocentric origin is longitude -122.4035°, latitude 37.7878° at
ellipsoid height 0 m. The horizontal frame uses that tangent origin. The
vertical axis independently retains NAVD88 orthometric metres, with no local
height offset. The survey grid is NAD83(2011) / San Francisco CS13 (EPSG:7131)
with NAVD88 height (EPSG:5703). Horizontal conversion uses the offline PROJ
operation to WGS84, then local east and north. Seam equality is a property
of the meshes. It does not describe absolute survey or datum accuracy.

The southwest corner of sf_i_j is (512 i, 512 j) in metres. glTF stores
(east, height, -north) with node translation (512 i, 0, -512 j). Blender
performs the axis conversion. Index bounds are full tile extents. Quadrants
use the origin, with zero indices east or north. Each ZIP name identifies
its quadrant and the starting indices of an 8 by 8 district group.

HOW TO INTERPRET THE SURFACES

The 0.25 m USGS terrain raster is sampled on a 4 m export lattice. This
keeps the complete installed scene practical. All XYZ values use exact
1/128 m steps. Adjacent samples have identical coordinates wherever both
districts have measured surface. Partial margins can end at survey voids.

The compiler segments elevated, locally planar returns on the 0.50 m
maximum surface raster. Sampled classified point returns corroborate roof
heights and screen water and bridge returns. The compiler excludes low
terrain at or below 1.5 m NAVD88 and level support patches. This can omit
real buildings on low ground, piers and quays. Simplified footprints and
flat roofs are estimates. Sloped, complex and vegetated sites can produce
omissions or false positives. Each floor extends below the lowest exported
terrain corner in its footprint's bounding rectangle. The terrain itself
is an open topographic surface.

See LICENSE-AND-CREDITS.txt for attribution and reuse.
