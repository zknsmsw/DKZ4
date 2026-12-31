"""Generate the original conductor, covers, brackets and material maps (Python 3)."""
from math import hypot
from struct import pack

from build_s410_lights import Mesh, ROOT

MESH = ROOT / "models/mesh/railroad/bj_dkz4"
TEX = ROOT / "textures/tracks/bj_dkz4"
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
# Each entry is (albedo, metal / gloss / ambient occlusion).
PALETTE = [
    ((68, 69, 69), (110, 55, 210)),      # base steel
    ((116, 103, 87), (48, 45, 226)),     # weathered bracket
    ((45, 48, 51), (4, 104, 202)),       # insulator
    ((108, 114, 119), (205, 115, 238)),  # conductor
    ((207, 209, 204), (224, 206, 255)),  # polished contact
    ((160, 156, 144), (4, 62, 240)),     # insulating cover
    ((114, 111, 103), (4, 48, 212)),     # return lip
    ((202, 192, 168), (18, 86, 246)),    # joint
]


def uv(index):
    return ((index + .5)/len(PALETTE), .5)


def box(mesh, center, size, color, ends=True):
    for i, (right, up) in enumerate(((Y, Z), (Z, X), (X, Y))):
        if i == 0 and not ends:
            continue
        for side in (1, -1):
            p = list(center)
            p[i] += side*size[i]/2
            mesh.panel(p, tuple(v*side for v in right), up, size[(i+1)%3],
                       size[(i+2)%3], paint=uv(color))


def profile(mesh, length, points, colors, x=0):
    # Extrude an open or closed section along the track, with no internal end faces.
    for (y, z), (y1, z1), color in zip(points, points[1:], colors):
        h = hypot(y1-y, z1-z)
        mesh.panel((x, (y+y1)/2, (z+z1)/2), X, (0, (y1-y)/h, (z1-z)/h),
                   length, h, paint=uv(color))


def conductor(length, lod, single):
    rail = Mesh()
    # S410 motor bogie shoe: y = 1.4175, z = 0.1465 above running surface.
    y = 1.4175
    top = .53 + .1465
    if lod == 2:
        profile(rail, length, [(1.35, .61), (1.35, .825), (1.55, .825), (1.55, .61)],
                [2, 5, 6])
        return rail

    if lod == 0:
        box(rail, (0, y, .554), (length, .135, .024), 3, False)
        box(rail, (0, y, .605), (length, .036, .078), 0, False)
        box(rail, (0, y, top-.017), (length, .106, .034), 4, False)
        # Hood leaves the inner side open for the pickup shoe.
        hood = [(1.345, .788), (1.345, .814), (1.365, .829), (1.528, .829),
                (1.55, .808), (1.55, .604), (1.532, .604), (1.532, .798),
                (1.522, .809), (1.363, .809), (1.363, .788), (1.345, .788)]
        profile(rail, length, hood, [6, 7, 5, 5, 6, 6, 0, 0, 6, 6, 6])
    else:
        box(rail, (0, y, top-.065), (length, .112, .13), 3, False)
        profile(rail, length, [(1.345, .788), (1.345, .829), (1.55, .829),
                               (1.55, .604)], [6, 5, 6])

    # The straight sections have three sleepers per 2 m. Pick the middle one.
    for i in range(1 if single else int(length/2)):
        x = 0 if single else -length/2 + 1 + 2*i
        box(rail, (x, 1.324, .399), (.16, .52, .046), 0)
        box(rail, (x, y, .482), (.104, .098, .12), 2)
        box(rail, (x, 1.556, .515), (.074, .044, .19), 1)
        if lod == 0:
            for h in (.445, .477, .509):
                box(rail, (x, y, h), (.14, .132, .012), 2)
            for dy in (1.125, 1.24):
                box(rail, (x, dy, .431), (.036, .036, .018), 3)
            box(rail, (x, 1.553, .699), (.052, .028, .21), 1)
            profile(rail, .043, [(1.343, .79), (1.343, .816), (1.364, .833),
                                  (1.53, .833), (1.554, .81)], [1, 7, 7, 1], x)
    return rail


def textures():
    # Constant UVs in the middle of each swatch keep materials in one draw call.
    for i, name in enumerate(("conductor", "finish")):
        header = pack("<BBB9xHHBB", 0, 0, 2, 128, 16, 24, 0)
        row = b"".join(bytes(entry[i][::-1])*16 for entry in PALETTE)
        (TEX / (name+".tga")).write_bytes(header + row*16)
    header = pack("<BBB9xHHBB", 0, 0, 2, 8, 8, 32, 8)
    (TEX / "hidden.tga").write_bytes(header + bytes(8*8*4))


if __name__ == "__main__":
    for folder in (MESH, TEX):
        folder.mkdir(exist_ok=True, parents=True)
    textures()
    pole = Mesh()
    box(pole, (0, 0, 0), (.02, .02, .02), 0)
    pole.save("hidden_pole", MESH)
    for length in (2, 4, 8, 16, 2/3):
        single = length < 1
        stem = "sleeper" if single else f"{length}m"
        for lod in range(3):
            conductor(length, lod, single).save(f"{stem}_lod{lod}", MESH)
