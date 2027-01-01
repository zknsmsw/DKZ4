"""Run with Python + lupa and a TF2 installation, without launching the game."""
import argparse
from collections import defaultdict
from math import asin, ceil, dist, floor, hypot, sqrt, tan
from pathlib import Path
import struct
import wave
from zipfile import ZipFile

from lupa.lua54 import LuaRuntime
from build_tunnel import section

RES = Path(__file__).resolve().parents[1] / "res"
ARCH = {(round(y,4),round(z,4)) for y,z in section()}


def nodes(node):
    yield node
    if node.children:
        for child in node.children.values():
            yield from nodes(child)


def read_lua(source):
    lua.execute(source)
    return lua.globals().data()


def load(path):
    return read_lua(path.read_bytes())


def check_resources(node, stock_textures=()):
    if node.mesh:
        mesh = RES / "models/mesh" / node.mesh
        blob = Path(str(mesh) + ".blob")
        assert mesh.is_file() and blob.is_file()
        desc = load(mesh)
        assert len(desc.subMeshes) == len(node.materials)
        for material in node.materials.values():
            for name, tex in load(RES / "models/material" / material).params.items():
                if name.startswith("map_"):
                    assert (RES / "textures" / tex.fileName).is_file() or tex.fileName in stock_textures, tex.fileName
        if not mesh.stem.startswith("s410"):
            buf = blob.read_bytes()
            for key, idx in desc.subMeshes[1].indices.items():
                attr = desc.vertexAttr[key]
                assert attr.offset + attr.count <= len(buf)
                assert idx.count % 12 == 0
                indices = struct.unpack_from(f"<{idx.count//4}I", buf, idx.offset)
                assert max(indices) < attr.count // (4 * attr.numComp)
    if not node.animations:
        return
    for event, anim in node.animations.items():
        a = load(RES / "models/animation" / anim.params.id)
        times = list(a.times.values())
        assert len(times) == len(a.transfs) and times == sorted(set(times))
        assert times[0] == 0 and times[-1] == (10000 if event == "forever" else 3170)
        for matrix in a.transfs.values():
            assert len(matrix) == 16
        if node.name in ("door_outer_left", "door_outer_right"):
            movement = .0285
            levels = [matrix[14] for matrix in a.transfs.values()]
            assert set(levels) == {0, movement}
            endpoints = (0, movement) if event.startswith("open") else (movement, 0)
            assert (levels[0], levels[-1]) == endpoints
            assert all(levels[times.index(t)] == movement for t in (1750, 2250, 2750))
            assert all(levels[times.index(t)] == 0 for t in (2025, 2525, 3025))
        elif event != "forever":
            start = a.transfs[1][13]
            assert a.transfs[2][13] == start and times[1] == 1750
            assert abs(start - a.transfs[len(times)][13]) == .66


def positions(name):
    mesh = RES / "models/mesh" / name
    attr = load(mesh).vertexAttr.position
    buf = Path(str(mesh) + ".blob").read_bytes()
    return list(struct.iter_unpack("<3f", buf[attr.offset:attr.offset+attr.count]))


def check_track():
    name = "bj_dkz4_third_rail"
    track = load(RES / "config/track" / (name + ".lua"))
    gap = load(RES / "config/track" / (name + "_gap.lua"))
    assert set(track) == set(gap)
    for key in set(track) - {"name", "desc", "trackStraightModel", "sleeperModel"}:
        if key == "speedCoeffs":
            assert dict(track[key]) == dict(gap[key])
        else:
            assert track[key] == gap[key], key
    assert track.railTrackWidth == 1.435 and track.trackDistance == 5
    assert track.speedLimit == 80/3.6 and track.yearFrom == 1969
    assert track.catenaryBase > 6 and track.catenaryHeight > 0 and track.catenaryPoleDistance > 0
    assert len(track.trackStraightModel) == len(gap.trackStraightModel) == 4
    for key in ("fillGroundTex", "borderGroundTex"):
        assert (game / "config/ground_texture" / track[key]).is_file()
    for icon_name in (name, name + "_module_catenary", name + "_gap", "bj_dkz4_station_track", "bj_dkz4_tunnel"):
        for scale, size in (("", (120, 75)), ("@2x", (240, 150))):
            icon = (RES / "textures/ui/tracks" / (icon_name+scale+".tga")).read_bytes()
            assert struct.unpack_from("<HH", icon, 12) == size

    with ZipFile(game / "models/model.zip") as models, ZipFile(game / "models/material.zip") as mats, \
            ZipFile(game / "textures/misc.zip") as misc:
        for key, path in track.items():
            if key == "tunnelWallMaterial":
                material = load(RES / "models/material" / path)
                assert material.type == "PHYSICAL" and material.params.map_albedo.wrapS == "REPEAT"
                assert (RES / "textures" / material.params.map_albedo.fileName).is_file()
                assert material.params.map_metal_gloss_ao.fileName in misc.namelist()
            elif key.endswith("Material") and key != "catenaryMaterial":
                assert "material/" + path in mats.namelist(), path
            if key.startswith("catenary") and key.endswith("Model"):
                pole = load(RES / "models/model" / path).lods[1].node.children[1]
                assert pole.materials[1] == track.catenaryMaterial
                check_resources(pole, misc.namelist())
        for key in ("railModel", "bumperModel", "switchSignalModel"):
            assert "model/" + track[key] in models.namelist()
        hidden = load(RES / "models/material" / track.catenaryMaterial).params
        alpha = (RES / "textures" / hidden.map_albedo_opacity.fileName).read_bytes()[21::4]
        assert hidden.alpha_test.cutout and len(alpha) == 64 and max(alpha) == 0

        # Compare the stock geometry and material slots against this game version.
        def sections(t):
            return [t.trackStraightModel[i] for i in range(1, 5)] + [t.sleeperModel]

        for length, path, plain in zip((2, 4, 8, 16, track.shapeSleeperStep), sections(track), sections(gap)):
            stem = "single_sleeper" if length < 1 else f"{length}m"
            assert plain == f"railroad/tracks/{stem}_high_speed.mdl"
            stock = read_lua(models.read("model/" + plain))
            segment = load(RES / "models/model" / path)
            assert len(segment.lods) == len(stock.lods) == 3
            for i, detail in segment.lods.items():
                ref = stock.lods[i]
                assert len(ref.node.children) == 1 and not ref.node.children[1].children
                assert (detail.visibleFrom, detail.visibleTo) == (ref.visibleFrom, ref.visibleTo)
                base, conductor = detail.node.children.values()
                orig = ref.node.children[1]
                assert base.mesh == orig.mesh and list(base.materials.values()) == list(orig.materials.values())
                assert all(abs(a-b) < 1e-6 for a, b in zip(base.transf.values(), orig.transf.values()))
                check_resources(conductor)
                x, y, z = zip(*positions(conductor.mesh))
                assert abs(min(x)+length/2) < 1e-5 and abs(max(x)-length/2) < 1e-5
                assert min(y) > 1 and max(y) < track.shapeWidth/2 and max(z) <= segment.boundingInfo.bbMax[3]
                if i < 3:
                    contact = track.railBase + track.railHeight + .1465
                    assert any(abs(h-contact) < 1e-6 for h in z)

    # The gap is for connecting track, never a station menu choice.
    lua.execute("""
        hidden = {}
        api = {res = {moduleRep = {
            getAll = function() return {"other", "trainstation_bj_dkz4_third_rail.lua",
                                        "trainstation_bj_dkz4_third_rail.luacatenary",
                                        "trainstation_bj_dkz4_third_rail_gap.lua", "unrelated",
                                        "trainstation_bj_dkz4_third_rail_gap.luacatenary",
                                        "trainstation_bj_dkz4_station_track.lua",
                                        "trainstation_bj_dkz4_station_track.luacatenary",
                                        "trainstation_bj_dkz4_tunnel.lua",
                                        "trainstation_bj_dkz4_tunnel.luacatenary"} end,
            setVisible = function(i, visible) assert(not visible) table.insert(hidden, i) end
        }}}
    """)
    load(RES.parent / "mod.lua").postRunFn()
    assert list(lua.globals().hidden.values()) == [1, 3, 5, 6, 7, 8, 9]
    print("OK: 15 third rail and 15 plain turnout LODs, contact height, matching electrification, station filter, icons.")


def check_sound(car):
    motor = len(car.engines) > 0
    base = "train_electric_modern" if motor else "waggon_modern"
    old = load(game / "config/sound_set" / (base + ".lua"))
    new = load(RES / "config/sound_set" / (car.soundSet.name + ".lua"))
    assert len(new.tracks) == len(old.tracks)
    for i, track in old.tracks.items():
        assert dict(track) == dict(new.tracks[i])
    for key in ["clacks", "horn"] if motor else ["clacks"]:
        assert list(old.events[key].names.values()) == list(new.events[key].names.values())
    for action in ["open", "close"]:
        event = new.events[action+"Doors"]
        assert len(event.names) == 1 and event.names[1].endswith("/" + action + ".wav")
        with wave.open(str(RES / "audio/effects" / event.names[1])) as w:
            assert w.getparams()[:3] == (1, 2, 44100)
            assert 3.17 <= w.getnframes()/44100 < 4
    for speed in (0, 12, 22):
        inputs = lua.table(speed=speed, speed01=speed/22.22, sideForce=.5, maxSideForce=1,
                           brakeDecel=.5, weight=car.weight, numAxles=4, gameSpeedUp=1)
        a, b = old.updateFn(inputs), new.updateFn(inputs)
        for i, track in a.tracks.items():
            assert dict(track) == dict(b.tracks[i])
        assert dict(a.events.clacks) == dict(b.events.clacks)


def check_portals():
    menu = load(RES / "config/tunnel/bj_dkz4_metro.lua")
    assert list(menu.carriers.values()) == ["RAIL"] and menu.yearFrom == 1969 and menu.yearTo == 0
    assert menu.name == "北京地铁隧道" and menu.cost > 0
    assert [len(row) for row in menu.portals.values()] == [1,1,3]
    for suffix,scale in (("",1),("@2x",2)):
        icon = (RES / "textures/ui/tunnels" / ("bj_dkz4_metro"+suffix+".tga")).read_bytes()
        assert struct.unpack_from("<HH",icon,12) == (60*scale,38*scale)
        assert icon[2] == 2 and icon[16] == 32 and max(icon[21::4]) == 255
    with ZipFile(game / "textures/misc.zip") as misc:
        stock = set(misc.namelist())
    for row,expected in zip(menu.portals.values(),[["single"],["double"],["left","middle","right"]]):
        assert [Path(f).stem for f in row.values()] == expected
        for filename in row.values():
            model = load(RES / "models/model" / filename)
            assert model.collider.type == "MESH" and len(model.lods) == 3
            bounds = model.boundingInfo
            axes = {"single":[0],"double":[-2.5,2.5]}.get(Path(filename).stem,[])
            end = 0
            for lod in model.lods.values():
                assert lod.visibleFrom == end < lod.visibleTo
                end = lod.visibleTo
                for node in lod.node.children.values():
                    check_resources(node,stock)
                    pts = positions(node.mesh)
                    for i,coords in enumerate(zip(*pts),1):
                        assert bounds.bbMin[i]-1e-5 <= min(coords) <= max(coords) <= bounds.bbMax[i]+1e-5, node.mesh
                    for axis in axes:
                        if node.name == "structure":
                            rim = {(round(y-axis,4),round(z,4)) for x,y,z in pts if abs(x+1.18)<1e-5}
                            assert ARCH <= rim, (node.mesh,ARCH-rim)
                        for j in range(0,len(pts),4):
                            _,yy,zz = zip(*pts[j:j+4])
                            if max(zz) > .48 and min(zz) < 4.12:
                                assert max(yy) < axis-1.92 or min(yy) > axis+1.92, (node.mesh,j)
    print("OK: rail tunnel selector, both icons, single/double/repeating portals and 15 portal LODs.")


def check_sleeves(points, length, radius):
    # At either end of a chord, the outermost wall must reach at least the
    # radial joint plane. Test every facet, not just the model bounding box.
    overhang = 2.35*tan(asin(length/(2*radius)))
    for s in (-1,1):
        segments = set()
        for i in range(0,len(points),4):
            block = points[i:i+4]
            xx = [s*x-length/2 for x,y,z in block]
            if min(xx) > -.1 or max(xx) < overhang+.05:
                continue
            segments.add(frozenset((round(y,4),round(z,4)) for x,y,z in block))
        profile = section(.035+s*.009)
        for a,b in zip(profile,profile[1:]):
            assert frozenset((round(y,4),round(z,4)) for y,z in (a,b)) in segments, (s,length,a,b)


def check_lining():
    main = load(RES / "config/track/bj_dkz4_third_rail.lua")
    tube = load(RES / "config/track/bj_dkz4_tunnel.lua")
    assert set(main) == set(tube)
    assert tube.name == "北京地铁第三轨 · 地铁隧道"
    assert tube.yearFrom == 1969 and tube.yearTo == 0
    for k in set(main)-{"name","desc","sleeperModel","trackStraightModel"}:
        if k == "speedCoeffs":
            assert dict(main[k]) == dict(tube[k])
        else:
            assert main[k] == tube[k], k
    # Conservative S410 rectangle on a level circular curve through both
    # bogie centres. Include the nose overhang and the inner chord offset.
    r = tube.minCurveRadiusBuild
    chord = sqrt(r*r-6.3**2)
    swept = max(r-chord+1.46, hypot(chord+1.46,9.861)-r)
    assert len(tube.trackStraightModel) == 4
    for i, length in enumerate((2,4,8,16,tube.shapeSleeperStep),1):
        def model(track):
            f = track.sleeperModel if length < 1 else track.trackStraightModel[i]
            return load(RES / "models/model" / f)
        tube_model, reference = model(tube), model(main)
        assert len(tube_model.lods) == 3
        bounds = tube_model.boundingInfo
        assert -tube.trackDistance/2 < bounds.bbMin[2] < bounds.bbMax[2] < tube.trackDistance/2
        for j, detail in tube_model.lods.items():
            ref = reference.lods[j]
            assert (detail.visibleFrom,detail.visibleTo) == (ref.visibleFrom,ref.visibleTo)
            parts = list(detail.node.children.values())
            for a,b in zip(parts[:2],ref.node.children.values()):
                assert a.mesh == b.mesh and list(a.materials.values()) == list(b.materials.values())
                assert list(a.transf.values()) == list(b.transf.values())
            assert [n.name for n in parts[2:]] == (["lining","lights"] if j<3 else ["lining"])
            for part in parts[2:]:
                check_resources(part)
                points = positions(part.mesh)
                for k,coords in enumerate(zip(*points),1):
                    assert bounds.bbMin[k] <= min(coords) <= max(coords) <= bounds.bbMax[k]
                for start in range(0,len(points),4):
                    _,yy,zz = zip(*points[start:start+4])
                    if max(zz) > .48 and min(zz) < 4.12:
                        assert max(yy) < -swept or min(yy) > swept, (part.mesh,start)
                if part.name == "lining":
                    check_sleeves(points,length,tube.minCurveRadius)
                    for end in (-1,1):
                        rim = {(round(y,4),round(z,4)) for x,y,z in points if abs(x-end*length/2)<1e-5}
                        assert ARCH <= rim, (part.mesh,ARCH-rim)
    print(f"OK: 15 tunnel LODs, continuous arches, S410 swept half-width {swept:.3f} m at R={r} m.")


def check_tunnel(result, datum, entries):
    inside, ends = result.edgeLists.values()
    assert inside.params.type == "bj_dkz4_station_track.lua" and not len(inside.snapNodes)
    assert ends.params.type == "bj_dkz4_tunnel.lua"
    assert list(ends.snapNodes.values()) == [0,3,4,7] and len(ends.edges) == 8
    assert ends.edgeTypeName == "bj_dkz4_metro.lua" and (RES / "config/tunnel" / ends.edgeTypeName).is_file()
    assert inside.edgeTypeName != ends.edgeTypeName, "Platform shares the approach tunnel lining"
    bore = load(RES / "config/tunnel" / inside.edgeTypeName)
    assert list(bore.carriers.values()) == ["RAIL"] and bore.yearFrom == bore.yearTo == -1
    assert [len(row) for row in bore.portals.values()] == [1,1,3]
    for model in {m for row in bore.portals.values() for m in row.values()}:
        portal = load(RES / "models/model" / model)
        assert max(portal.boundingInfo.bbMax.values()) <= .01
        assert min(portal.boundingInfo.bbMin.values()) >= -.01
        assert portal.lods[1].node.children[1].materials[1] == "track/bj_dkz4/hidden.mtl"
    for track in (inside, ends):
        assert track.edgeType == "TUNNEL"
        assert track.type == "TRACK" and track.params.catenary and not track.alignTerrain
    for i in range(2):
        for j, delta in enumerate((-12,0,0,12)):
            ref, tan = inside.edges[4*i+(1 if j < 2 else 4)].values()
            pos, direction = ends.edges[4*i+j+1].values()
            assert list(pos.values()) == [ref[1]+delta*tan[1]/60,ref[2],datum]
            assert list(direction.values()) == [tan[1]/5,0,0]
    main = load(RES / "config/track/bj_dkz4_third_rail.lua")
    approach = load(RES / "config/track" / ends.params.type)
    sub = load(RES / "config/track" / inside.params.type)
    assert approach.tunnelWallMaterial == main.tunnelWallMaterial == "track/bj_dkz4/concrete.mtl"
    assert main.tunnelHullMaterial == approach.tunnelHullMaterial == "track/tunnel_hull.mtl"
    assert sub.tunnelHullMaterial == sub.tunnelWallMaterial != sub.catenaryMaterial
    lining = load(RES / "models/material" / sub.tunnelWallMaterial)
    p = lining.params
    assert lining.type == "PHYS_TRANSPARENT" and p.alpha_test.cutout and not p.polygon_offset.forceDepthWrite
    tga = (RES / "textures" / p.map_albedo_opacity.fileName).read_bytes()
    assert tga[2] == 2 and tga[16] == 32 and tga[17] & 15 == 8
    w,h = struct.unpack_from("<HH",tga,12)
    alpha = tga[18+tga[0]+3::4]
    assert len(alpha) == w*h and max(alpha)*p.alpha_scale.alphaScale < 255*p.alpha_test.alphaThreshold
    for k in set(main)-{"tunnelWallMaterial","tunnelHullMaterial","name","desc","yearFrom","yearTo"}:
        if k in ("speedCoeffs", "trackStraightModel"):
            assert dict(sub[k]) == dict(main[k])
        else:
            assert sub[k] == main[k], k
    assert len(result.colliders) == len(entries)
    assert len(result.terrainAlignmentLists[1].faces) == len(entries)
    holes = [face for face in result.groundFaces.values() if face.modes[1].key == "hole.lua"]
    assert len(holes) == len(entries)
    for x,y,z in entries:
        assert any(abs(c.transf[13]-x) < .001 and abs(c.transf[14]-y) < 7 for c in result.colliders.values())
        assert any(abs(f.face[1][1]+1.94-x) < .001 and
                   abs(abs((f.face[1][2]+f.face[3][2])/2-y)-7.8) < .001 for f in holes)


def check_return_stairs(graph, panels, entry, island, datum):
    """Sample the walk line against the transformed mesh, including adjoining landings."""
    x, y, _ = entry
    side = 1 if y > 0 else -1
    base = 15 if island else 13
    start = datum+(8 if island else 1.61)
    end = -7 if island else -8.39
    if end-start < 1:
        return
    current = (x,side*base,start)
    previous = None
    hits = 0
    while current != (x,side*base,end):
        choices = [v for v in graph[current] if v != previous and abs(v[1]) >= base-1.401]
        if previous is None:
            choices = [v for v in choices if abs(v[1]) > base]
        assert len(choices) == 1, (current, choices)
        dest = choices[0]
        samples = ceil(dist(current,dest)/.22)
        for i in range(samples):
            a,b,c = (u+(v-u)*(i+.5)/samples for u,v in zip(current,dest))
            support = False
            for xmin,xmax,ymin,ymax,zmin,zmax in panels[floor(a),floor(b)]:
                if xmin-.001 <= a <= xmax+.001 and ymin-.001 <= b <= ymax+.001:
                    if zmax-zmin < .001 and abs(zmax-c) < .19:
                        support = True
                    # Sloped stair stringers span several metres. Horizontal and
                    # vertical faces give the clearance to the floor above.
                    if zmax-zmin < .001 or xmax-xmin < .001 or ymax-ymin < .001:
                        assert zmax < c+.22 or zmin > c+2.1, (a,b,c,zmin,zmax)
            assert support, (a,b,c)
        hits += 1
        assert hits < 40
        previous, current = current, dest


def check_station(variant, depth_index=None):
    island = variant in ("ground","guomao")
    datum, year = {"ground":(0,1999), "elevated":(8,2003),
                   "guomao":(-15,1999), "bajiao":(-10,1969)}[variant]
    track_y, wait_y, edge_y = (7.5, 4.37, 5.96) if island else (2.5, 5.63, 4.04)
    path = "station/rail/bj_dkz4_" + variant
    con = load(RES / "construction" / (path + ".con"))
    assert con.type == "RAIL_STATION" and con.availability.yearFrom == year
    assert (game / "config/sound_set" / (con.soundConfig.soundSet.name + ".lua")).is_file()
    for suffix, dims in (("", (120, 75)), ("@2x", (240, 150))):
        icon = (RES / "textures/ui/construction" / (path + suffix + ".tga")).read_bytes()
        assert struct.unpack_from("<HH", icon, 12) == dims
    params = lua.table()
    if datum < 0:
        option = con.params[1]
        assert option.key == "dkz4Depth" and option.defaultIndex == 1
        depths = [-datum, 20, 25]
        assert list(option["values"].values()) == [f"{d} 米" for d in depths]
        if depth_index is not None:
            params.dkz4Depth = depth_index
        datum = -depths[depth_index if depth_index is not None else option.defaultIndex]
    result = con.updateFn(params)
    for ground in result.groundFaces.values():
        assert (game / "config/ground_texture" / ground.modes[1].key).is_file()
    assert len(result.models) == 1 and len(result.edgeLists) == (2 if datum < 0 else 1)
    track = result.edgeLists[1]
    assert track.type == "TRACK" and track.alignTerrain == (datum == 0) and len(track.edges) == 8
    if datum >= 0:
        assert track.params.catenary and track.params.type == "bj_dkz4_third_rail.lua"
        assert list(track.snapNodes.values()) == [0, 3, 4, 7]
    if datum == 0:
        assert not track.edgeType and not track.edgeTypeName
    elif datum > 0:
        assert track.edgeType == "BRIDGE"
        bridge = load(RES / "config/bridge" / track.edgeTypeName)
        for n in (0, 1, 2):
            cells = bridge.updateFn(lua.table(pillarHeights=lua.table_from([8]*n),
                                              railingIntervals=lua.table_from([{}]*(n+1))))
            assert len(cells.pillarModels) == n and len(cells.railingModels) == n+1
            assert (RES / "models/model" / cells.railingModels[1][1][1].id).is_file()
    model = load(RES / "models/model" / result.models[1].id)
    assert len(model.lods) == 3
    if datum < 0:
        assert abs(model.collider.transf[15]-datum-(3.9 if island else 2.94)) < 1e-6
    lo, hi = (tuple(v.values()) for v in (model.boundingInfo.bbMin, model.boundingInfo.bbMax))
    panels = defaultdict(list)
    end = 0
    for detail in model.lods.values():
        assert detail.visibleFrom == end < detail.visibleTo
        end = detail.visibleTo
        for node in detail.node.children.values():
            check_resources(node)
            t = list(node.transf.values())
            assert t[0] == t[5] and abs(t[0]) == t[10] == 1
            points = [(t[0]*x+t[12], t[5]*y+t[13], z+t[14]) for x,y,z in positions(node.mesh)]
            if datum < 0:
                # No hall or platform structure may protrude through the surface.
                for x,y,z in points:
                    if z > 0:
                        assert (abs(abs(x)-28) <= 3 and 20 <= abs(y) <= 32.5) if island else (
                            abs(x) <= 3 and 22.6 <= abs(y) <= 35.1), (x,y,z)
            for i, axis in enumerate(zip(*points)):
                assert lo[i] <= min(axis) and max(axis) <= hi[i], (node.mesh, i, min(axis), max(axis))
            # Every station panel has four consecutive vertices. Test the whole
            # panel envelope, including beams spanning both tracks.
            for j in range(0,len(points),4):
                xx, yy, zz = zip(*points[j:j+4])
                # Check the view from each track to the waiting strip along the
                # platform. Ignore end walls, fittings below eye level and signs.
                if (datum < 0 and min(xx) < 58 and max(xx) > -58
                        and min(zz) <= datum+2.85 <= max(zz)):
                    for side in (-1,1):
                        a, b = sorted((side*track_y, side*wait_y))
                        assert max(yy) < a or min(yy) > b, (node.mesh, "blocked platform", j)
                if datum <= -20 and detail.visibleFrom == 0 and max(map(abs,yy)) >= 10:
                    bounds = (min(xx),max(xx),min(yy),max(yy),min(zz),max(zz))
                    for a in range(floor(bounds[0]),floor(bounds[1])+1):
                        for b in range(floor(bounds[2]),floor(bounds[3])+1):
                            panels[a,b].append(bounds)
                if max(zz) > datum+.48 and min(zz) < datum+4.12:
                    for axis in (-track_y, track_y):
                        assert max(yy) < axis-1.46 or min(yy) > axis+1.46, (node.mesh,j)
            if node.name == "structure":
                for side in (-1,1):
                    assert any(abs(y-side*edge_y) < 1e-4 and abs(z-datum-1.61) < 1e-4 for x,y,z in points)
                    if datum < 0:
                        for entrance_side in (-1,1):
                            rim = {(round(y-side*track_y,4),round(z-datum,4))
                                   for x,y,z in points if abs(x-entrance_side*60)<1e-5}
                            assert ARCH <= rim, (node.mesh,side,entrance_side,ARCH-rim)
    for label in model.metadata.labelList.labels.values():
        assert label.type == "STATION_NAME" and label.childId == "RootNode"
    net = model.metadata.transportNetworkProvider
    graph, points, entries = defaultdict(set), [], set()
    for lane in net.laneLists.values():
        assert list(lane.transportModes.values()) == ["PERSON"] and len(lane.nodes)%2 == 0
        for i in range(1, len(lane.nodes)+1, 2):
            a, b = lane.nodes[i], lane.nodes[i+1]
            u, v = tuple(a[1].values()), tuple(b[1].values())
            assert u != v and v not in graph[u]
            if island or datum < 0:
                for axis in (-track_y,track_y):
                    if min(u[1],v[1]) <= axis+1.46 and max(u[1],v[1]) >= axis-1.46:
                        assert min(u[2],v[2]) >= datum+6.3, "Pedestrian crossing the running line"
            for vertex in (a, b):
                assert vertex[3] > 0 and dist(tuple(vertex[2].values()), tuple(y-x for x,y in zip(u,v))) < 1e-6
            graph[u].add(v)
            graph[v].add(u)
            points.extend([u, v])
            if lane.linkable:
                entries.update(p for p in (u,v) if p[2] == 0)
    dx, dy = {"guomao":(28,32.5), "bajiao":(0,35.1), "ground":(17.3,23.5), "elevated":(0,16.5)}[variant]
    expected = {(x,y,0) for x in (-dx,dx) for y in (-dy,dy)}
    assert entries == expected
    if datum < 0:
        check_tunnel(result, datum, entries)
        for label in model.metadata.labelList.labels.values():
            z = label.transf[15]+label.size[2]/2
            assert any(abs(z-level)<.001 for level in (3.33,datum+4.52,datum+3.42,datum+10.97))
        for x,y,_ in entries:
            check_return_stairs(graph, panels, (x,y,0), island, datum)
            s = 1 if y > 0 else -1
            base = 15 if island else 13
            h = datum+(8 if island else 1.61)
            levels = (-datum-(15 if island else 10))//5
            for i in range(levels):
                a = (x+s*7,s*(base+3),h+i*5)
                b = (x+s*7,s*(base+7.5),h+i*5+2.5)
                assert b in graph[a]
                a = (x+s*4,s*(base+7.5),h+i*5+2.5)
                b = (x+s*4,s*(base+3),h+i*5+5)
                assert b in graph[a]
    for entry in entries:
        seen, todo = set(), [entry]
        while todo:
            p = todo.pop()
            if p not in seen:
                seen.add(p)
                todo.extend(graph[p])
        if variant == "bajiao":
            assert seen == {p for p in graph if p[1]*entry[1] > 0}
        else:
            assert seen == set(graph)
    assert len(net.terminals) == len(result.terminalGroups) == 2
    for i, side in enumerate((-1, 1)):
        group = result.terminalGroups[i+1]
        assert list(group.terminals[1].values()) == [0, i]
        assert group.vehicleNodeOverride == i*4+1
        direction = side if island else -side
        for j, x in enumerate((-60,0,0,60)):
            pos, tan = track.edges[4*i+j+1].values()
            assert tuple(pos.values()) == (direction*x,side*track_y,datum)
            assert tuple(tan.values()) == (direction*60,0,0)
            assert (side*wait_y-pos[2])*tan[1] < 0, "Conductor on platform side"
        terminal = net.terminals[i+1]
        wait = {2*e+k for e in terminal.personEdges.values() for k in (0,1)}
        assert len(wait) == (28 if variant == "guomao" else 20) and set(terminal.personNodes.values()) <= wait
        assert all(dist(points[j][1:], (side*wait_y,datum+1.61)) < 1e-6 for j in wait)
        if datum < 0:
            # In the stock double platform, each track lies to the left of
            # its directed waiting edges. Compare to the actual stopping track.
            rail_y = track.edges[group.vehicleNodeOverride+1][1][2]
            for e in terminal.personEdges.values():
                a, b = points[2*e:2*e+2]
                assert (b[0]-a[0])*(rail_y-a[1]) > 0, (variant, datum, side, e, "facing away from track")
            alight = [points[j] for j in terminal.personNodes.values()]
            assert len(alight) == len(set(alight)) and set(alight) == {points[j] for j in wait}
            assert (alight[0][0], alight[-1][0]) == (-58,58)
    print(f"OK: {variant} at {datum} m, 3 LODs, 2 powered tracks, 4 snaps, 2 terminals, {len(entries)} linked entries.")


def check_train(destination):
    lua.execute('commonapi = {supports = function(s) return s == "LINE_DESTINATION" end}'
                if destination else "commonapi = nil")
    vehicles = load(RES / "config/multiple_unit/bj_dkz4_s410.lua").vehicles
    assert len(vehicles) == 6
    for i, vehicle in vehicles.items():
        cab = i in (1, 6)
        assert vehicle.forward == (i != 6)
        model = load(RES / "models/model" / vehicle.name)
        car = model.metadata.railVehicle
        check_sound(car)
        # Sitting animation adds the hip height. The saloon floor is at 1.080 m
        # and the cushion surface at 1.503 m in the near body mesh.
        seats = model.metadata.seatProvider.seats
        assert len(seats) == 36
        for j, seat in seats.items():
            assert seat.animation == "sitting" and not seat.crew
            assert abs(seat.transf[15] - 1.090) < 1e-5, (vehicle.name, j, seat.transf[15])
        labels = model.metadata.labelList.labels
        assert len(labels) == (6 if destination else 2) + cab
        assert len(model.lods) == len(car.configs) == 3
        for lod, detail in model.lods.items():
            tree = list(nodes(detail.node))
            by_name = {n.name: n for n in tree}
            for node in tree:
                check_resources(node)
            for label in labels.values():
                assert by_name[label.childId].mesh and label.fitting == "SCALE"
                terminal = label.childId == "cab_screen" or label.childId.endswith("_terminal")
                if label.filter == "NONE" and destination and terminal:
                    assert label.type == "LINE_DESTINATION"
                else:
                    assert label.type == "NEXT_STOP"
            for side in ("left", "right"):
                bank = by_name["door_outer_mount_" + side]
                assert bank.transf[13] == (-.345 if cab else -.455)
                assert bank.transf[6] == (1 if side == "left" else -1)
                a = by_name["door_outer_" + side].animations
                assert set(a) == {v+k for v in ("open", "close")
                                  for k in ("_all_doors", "_doors_" + side)}
            assert sum(1 for n in tree if n.mesh and n.mesh.endswith("/door_outer.msh")) == 2
            if cab:
                cfg = car.configs[lod]
                ids = [cfg[k][1] for k in ("frontForwardParts", "backForwardParts",
                                          "frontBackwardParts", "backBackwardParts")]
                assert len(set(ids)) == 4
                assert [Path(tree[t].mesh).stem for t in ids] == ["halogen", "tail_led"]*2
    print("OK: 6 cars, 216 seat heights, 18 LODs, door events, meshes, displays, stock running audio.",
          "Simulated LINE_DESTINATION" if destination else "Vanilla")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("game", type=Path, help="Transport Fever 2 installation folder")
    parser.add_argument("--mod", type=Path, default=RES.parent, help="S410 folder to check")
    args = parser.parse_args()
    game = args.game / "res"
    RES = args.mod.resolve() / "res"
    lua = LuaRuntime()
    lua.globals().package.path = ";".join((p / "scripts/?.lua").as_posix() for p in (RES, game))
    lua.execute("function math.mapClamp(x,a,b,c,d) return c+(d-c)*math.max(0,math.min(1,(x-a)/(b-a))) end")
    check_train(False)
    check_train(True)
    check_track()
    check_portals()
    check_lining()
    check_station("elevated")
    check_station("ground")
    for station in ("guomao","bajiao"):
        for index in (None,0,1,2):
            check_station(station,index)
