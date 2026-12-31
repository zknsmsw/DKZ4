"""Run with Python + lupa and a TF2 installation, without launching the game."""
import argparse
from pathlib import Path
import struct
import wave
from zipfile import ZipFile

from lupa.lua54 import LuaRuntime

RES = Path(__file__).resolve().parents[1] / "res"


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
    for suffix in ("", "_module_catenary", "_gap"):
        for scale, size in (("", (120, 75)), ("@2x", (240, 150))):
            icon = (RES / "textures/ui/tracks" / (name+suffix+scale+".tga")).read_bytes()
            assert struct.unpack_from("<HH", icon, 12) == size

    with ZipFile(game / "models/model.zip") as models, ZipFile(game / "models/material.zip") as mats, \
            ZipFile(game / "textures/misc.zip") as misc:
        for key, path in track.items():
            if key.endswith("Material") and key != "catenaryMaterial":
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
                                        "trainstation_bj_dkz4_third_rail_gap.luacatenary"} end,
            setVisible = function(i, visible) assert(not visible) table.insert(hidden, i) end
        }}}
    """)
    load(RES.parent / "mod.lua").postRunFn()
    assert list(lua.globals().hidden.values()) == [1, 3, 5]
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
