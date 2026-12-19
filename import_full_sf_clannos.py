# SPDX-License-Identifier: MIT OR GPL-3.0-or-later
# Copyright (c) 2026 CLANNOS LTD (SC881592).
# This Blender import helper script ONLY is dual-licensed under the MIT License
# OR the GNU General Public License v3.0 or later (your choice) for clean Blender bpy
# compatibility. Clannos's private compiler, web app, AI models and CLANNOS(TM)
# branding remain all rights reserved. World .glb files carry CC BY 4.0 (see LICENSE-AND-CREDITS.txt).

"""Import Clannos San Francisco districts into Blender 4.5 or later (4.5 LTS certified).

Import the Market Street Starter Block separately. It overlaps sf_-1_-1,
sf_-1_0, sf_0_-1 and sf_0_0 with 0/39 shared native roof IDs. The helper
raises viewport Clip End to at least 30000 m for wide views.

Unzip the regional packs you want into the same directory. Open this script
in Blender's Scripting workspace and choose Run Script. Pick DISTRICTS.json
and the import scope in the file browser. The command is also available from
File > Import or F3 after running the script. The import is undoable.

For Blender background mode, pass your choices after a double dash:
    --manifest /path/to/DISTRICTS.json --district sf_0_0
    --manifest /path/to/DISTRICTS.json --quadrant NW
    --manifest /path/to/DISTRICTS.json

All and Quadrant load the matching district files present on disk and report
the rest as unavailable. District requires the exact selected file.
"""

import argparse
import hashlib
import json
import re
import struct
import sys
from pathlib import Path


MANIFEST_NAME = "DISTRICTS.json"
TERRAIN = "01_MEASURED_TERRAIN_USGS_2023"
BUILDINGS = "02_INFERRED_BUILDINGS_USGS_LIDAR"
LAYERS = (TERRAIN, BUILDINGS)
QUADRANTS = ("NE", "NW", "SE", "SW")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_manifest(path):
    path = Path(path).resolve(strict=True)
    manifest = json.loads(path.read_text(encoding="utf-8-sig"))
    require(isinstance(manifest.get("complete"), bool), "Missing manifest coverage status.")
    origin = manifest["origin"]
    require(all(type(origin.get(axis)) in (int, float) for axis in ("lon", "lat", "h")),
            "The manifest must document the shared geographic origin.")
    require(bool(manifest["districts"]), "The manifest contains no district rows.")
    ids = set()
    for row in manifest["districts"]:
        district = row["id"]
        require(re.fullmatch(r"sf_-?\d+_-?\d+", district) and district not in ids,
                f"Invalid or repeated district ID {district!r}.")
        ids.add(district)
        require(row["path"] == f"districts/{district}.glb" and row["quadrant"] in QUADRANTS,
                f"Unexpected path or quadrant for {district}.")
        require(type(row["bytes"]) is int and row["bytes"] > 20
                and re.fullmatch(r"[0-9a-f]{64}", row["sha256"]),
                f"Missing size or SHA-256 for {district}.")
        require(type(row["buildings"]) is int and row["buildings"] >= 0,
                f"Invalid building count for {district}.")
    return path, manifest


def resolve_selection(path, manifest, scope, key):
    key = key.strip()
    if scope == "DISTRICT":
        candidates = [row for row in manifest["districts"] if row["id"] == key.lower()]
        require(candidates, f"Unknown district {key!r}. Check DISTRICTS.json for the district ID.")
    elif scope == "QUADRANT":
        require(key.upper() in QUADRANTS, f"Choose one of {', '.join(QUADRANTS)} for the quadrant.")
        candidates = [row for row in manifest["districts"] if row["quadrant"] == key.upper()]
        require(candidates, f"No compiled districts are listed for {key.upper()}.")
    else:
        require(scope == "ALL", f"Unknown import scope {scope!r}.")
        candidates = manifest["districts"]
    installed, missing = [], []
    for row in candidates:
        candidate = path.parent / row["path"]
        if not candidate.is_file():
            missing.append(row["id"])
            continue
        resolved = candidate.resolve(strict=True)
        require(resolved.is_relative_to(path.parent), f"District file is outside the extracted pack: {candidate}.")
        installed.append((row, resolved))
    if scope == "DISTRICT" and missing:
        raise ValueError(f"District {missing[0]} is absent. Extract its regional pack alongside DISTRICTS.json.")
    require(installed, "No district files for this selection. Extract the relevant regional packs alongside the manifest.")
    return installed, missing


def verify_glb(row, path):
    with path.open("rb") as source:
        require(path.stat().st_size == row["bytes"], f"GLB byte size mismatch for {path.name}.")
        require(hashlib.file_digest(source, "sha256").hexdigest() == row["sha256"],
                f"SHA-256 mismatch for {path.name}. Re-extract its original regional pack.")
        source.seek(0)
        header = source.read(20)
        require(len(header) == 20, f"{path.name} has a truncated GLB header.")
        magic, version, length, json_length, chunk_type = struct.unpack("<4sIII4s", header)
        require(magic == b"glTF" and version == 2 and chunk_type == b"JSON"
                and length == row["bytes"]
                and 0 < json_length <= min(length - 20, 16 * 1024 * 1024),
                f"GLB size or header mismatch for {path.name}.")
        document = json.loads(source.read(json_length))
        require(isinstance(document, dict), f"Invalid glTF JSON root in {path.name}.")
        require(not any("uri" in entry for kind in ("buffers", "images")
                        for entry in document.get(kind, []) if isinstance(entry, dict)),
                f"{path.name} contains an external or embedded URI. Clannos districts use self-contained GLB buffers.")
        require(not any(document.get(key) for key in ("skins", "animations", "cameras")),
                f"{path.name} contains unsupported scene data.")
        scenes = document.get("scenes")
        nodes = document.get("nodes")
        require(isinstance(scenes, list) and len(scenes) == 1 and isinstance(nodes, list),
                f"Expected one scene and a node list in {path.name}.")
        scene = scenes[0]
        roots = [nodes[index].get("name") for index in scene.get("nodes", [])]
        require(len(roots) == len(LAYERS) and set(roots) == set(LAYERS),
                f"Expected the two Clannos layer nodes in {path.name}.")


def new_collection(bpy, parent, name):
    collection = bpy.data.collections.new(name)
    parent.children.link(collection)
    return collection


def import_tile(bpy, context, city, layers, row, path):
    district = row["id"]
    pending = new_collection(bpy, city, f"Import {district}")
    tile_layer = context.view_layer.layer_collection.children[city.name].children[pending.name]
    with context.temp_override(collection=pending, layer_collection=tile_layer):
        # Blender reads the unit scale when it creates glTF geometry.
        scene = context.scene
        scene.unit_settings.system = "METRIC"
        scene.unit_settings.scale_length = 1.0
        result = bpy.ops.import_scene.gltf(
            filepath=str(path), merge_vertices=False, import_scene_as_collection=True,
            import_select_created_objects=False, import_scene_extras=True,
            import_unused_materials=False, import_shading="NORMALS",
        )
    require(result == {"FINISHED"}, f"Blender glTF import failed for {district}.")
    members_by_root = {}
    for obj in pending.objects:
        root = obj
        while root.parent:
            root = root.parent
        members_by_root.setdefault(root, []).append(obj)
    require(len(members_by_root) == len(LAYERS) and not pending.children,
            f"Unexpected imported hierarchy for {district}.")
    roots = {obj.name: obj for obj in members_by_root}
    groups = {}
    mesh_counts = {}
    for layer_name in LAYERS:
        root_matches = [obj for name, obj in roots.items() if re.fullmatch(re.escape(layer_name) + r"(?:\.\d+)?", name)]
        require(len(root_matches) == 1, f"No unique {layer_name} root in {district}.")
        root = root_matches[0]
        members = members_by_root[root]
        require(all(obj.type in {"EMPTY", "MESH"} for obj in members),
                f"Unexpected object in {district} {layer_name}.")
        meshes = [obj for obj in members if obj.type == "MESH" and obj.data.polygons]
        if layer_name == BUILDINGS:
            require(bool(meshes) == bool(row["buildings"]), f"Building presence disagrees with the manifest for {district}.")
        group = new_collection(bpy, layers[layer_name], district if layer_name == TERRAIN else f"{district} buildings")
        group["district_id"] = district
        group["sha256"] = row["sha256"]
        for obj in members:
            if obj.type == "EMPTY" and len(members) == 1:
                bpy.data.objects.remove(obj, do_unlink=True)
            else:
                group.objects.link(obj)
                pending.objects.unlink(obj)
        groups[layer_name] = group
        mesh_counts[layer_name] = len(meshes)
    require(not pending.objects, f"Unexpected ungrouped objects in {district}.")
    bpy.data.collections.remove(pending)
    return {"groups": groups, "mesh_counts": mesh_counts, "row": row}


def import_districts(context, manifest_path, scope="ALL", key=""):
    """Import verified GLBs, preserving their native metre-scale transforms."""
    import bpy

    require(tuple(bpy.app.version[:2]) >= (4, 5), "Use Blender 4.5 LTS or later.")
    require(context.mode == "OBJECT", "Switch to Object Mode before importing districts.")
    path, manifest = read_manifest(manifest_path)
    installed, missing = resolve_selection(path, manifest, scope, key)
    origin = json.dumps(manifest["origin"], sort_keys=True, allow_nan=False)
    scene_root = context.scene.collection
    city = next((collection for collection in scene_root.children if collection.get("clannos_sf")), None)
    layers = {}
    loaded = {}
    if city is not None:
        require(city.get("origin_json") == origin, "The existing Clannos collection has a different geographic origin.")
        layers = {collection.get("layer"): collection for collection in city.children}
        require(all(name in layers for name in LAYERS), "The existing Clannos collection is missing a layer.")
        loaded_t = {c.get("district_id"): c.get("sha256") for c in layers[TERRAIN].children}
        loaded_b = {c.get("district_id"): c.get("sha256") for c in layers[BUILDINGS].children}
        loaded = {did: sha for did, sha in loaded_t.items() if loaded_b.get(did) == sha}

    pending, skipped = [], []
    for row, glb in installed:
        district = row["id"]
        if district in loaded:
            require(loaded[district] == row["sha256"], f"A different revision of {district} already exists in this scene.")
            skipped.append(district)
        else:
            verify_glb(row, glb)
            pending.append((row, glb))

    datablocks = (bpy.data.objects, bpy.data.collections, bpy.data.meshes, bpy.data.materials, bpy.data.images,
                  bpy.data.scenes, bpy.data.cameras, bpy.data.lights, bpy.data.armatures, bpy.data.actions)
    before = [set(data) for data in datablocks]
    imported = {}
    units = context.scene.unit_settings
    previous_system, previous_scale = units.system, units.scale_length
    try:
        if city is None:
            city = new_collection(bpy, scene_root, "Clannos San Francisco")
            city["clannos_sf"] = True
            city["origin_json"] = origin
            city["axes"] = "East, North, NAVD88 height"
            city["metres_per_blender_unit"] = 1.0
            for name in LAYERS:
                layer = new_collection(bpy, city, name)
                layer["layer"] = name
                layers[name] = layer
        for row, glb in pending:
            imported[row["id"]] = import_tile(bpy, context, city, layers, row, glb)
    except Exception:
        if pending:
            units.system = previous_system
            units.scale_length = previous_scale
        created = [item for data, original in zip(datablocks, before) for item in data if item not in original]
        if created:
            bpy.data.batch_remove(ids=created)
        raise

    if imported:
        context.view_layer.update()
        for screen in bpy.data.screens:
            for area in screen.areas:
                for space in area.spaces:
                    if space.type == "VIEW_3D":
                        space.clip_end = max(space.clip_end, 30000.0)
    return {"districts": imported, "already_loaded": skipped, "unavailable": missing, "manifest": manifest}


def summary(result):
    text = (f"Imported {len(result['districts'])} districts. Already loaded {len(result['already_loaded'])}. "
            f"Unavailable in this selection {len(result['unavailable'])}.")
    if not result["manifest"]["complete"]:
        text += " This manifest describes partial San Francisco coverage."
    return text


def show_import_dialog():
    import bpy
    from bpy.props import EnumProperty, StringProperty
    from bpy_extras.io_utils import ImportHelper

    class CLANNOS_OT_import_sf(bpy.types.Operator, ImportHelper):
        """Load extracted San Francisco GLBs at their shared geographic origin"""

        bl_idname = "clannos.import_sf"
        bl_label = "Import Clannos San Francisco"
        bl_options = {"REGISTER", "UNDO"}
        filename_ext = ".json"

        filter_glob: StringProperty(default=MANIFEST_NAME, options={"HIDDEN"})
        scope: EnumProperty(name="Scope", items=[
            ("ALL", "All installed districts", "Load every district present alongside the manifest"),
            ("DISTRICT", "One district", "Load one district by its manifest ID"),
            ("QUADRANT", "Quadrant", "Load installed districts in one quadrant"),
        ])
        district: StringProperty(name="District ID", default="sf_0_0")
        quadrant: EnumProperty(name="Quadrant", items=[(name, name, "") for name in QUADRANTS])

        def draw(self, context):
            self.layout.prop(self, "scope")
            if self.scope == "DISTRICT":
                self.layout.prop(self, "district")
            elif self.scope == "QUADRANT":
                self.layout.prop(self, "quadrant")

        def execute(self, context):
            key = self.district if self.scope == "DISTRICT" else self.quadrant
            try:
                result = import_districts(context, self.filepath, self.scope, key)
            except (OSError, ValueError, KeyError, RuntimeError, TypeError, AttributeError, IndexError) as error:
                self.report({"ERROR"}, str(error))
                return {"CANCELLED"}
            self.report({"INFO"}, summary(result))
            return {"FINISHED"}

    def menu_entry(self, context):
        self.layout.operator("clannos.import_sf", text="Clannos San Francisco (DISTRICTS.json)")

    registered = getattr(bpy.types, "CLANNOS_OT_import_sf", None)
    if registered is None:
        bpy.utils.register_class(CLANNOS_OT_import_sf)
        bpy.types.TOPBAR_MT_file_import.append(menu_entry)
    script = Path(getattr(getattr(getattr(bpy.context, "space_data", None), "text", None), "filepath", "") or __file__).resolve()
    bpy.ops.clannos.import_sf("INVOKE_DEFAULT", filepath=str(script.with_name(MANIFEST_NAME)))


def main():
    import bpy

    if not bpy.app.background:
        show_import_dialog()
        return
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=Path(__file__).with_name(MANIFEST_NAME))
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--district")
    selection.add_argument("--quadrant", choices=QUADRANTS)
    options = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    scope = "DISTRICT" if options.district else "QUADRANT" if options.quadrant else "ALL"
    result = import_districts(bpy.context, options.manifest, scope, options.district or options.quadrant or "")
    print(summary(result), flush=True)


if __name__ == "__main__":
    main()
