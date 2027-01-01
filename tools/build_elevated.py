"""Build the Batong-inspired side-platform station. Metres, ground at z=0."""
from math import dist
from struct import pack

from build_s410_lights import Mesh, ROOT

SUB = "station/rail/bj_dkz4"
MESH = ROOT / "models/mesh" / SUB
TEX = ROOT / "textures/models" / SUB
P = 8 + .53 + 1.08  # Track datum + rail head + S410 saloon floor
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
# Albedo, metallic, gloss. Single atlas for all opaque surfaces.
COLORS = {
    "shell": ("ebece6", 42, 110), "trim": ("b4c4cd", 130, 135),
    "blue": ("225c95", 56, 120), "navy": ("123657", 32, 110),
    "ink": ("202e39", 36, 92), "steel": ("80919b", 158, 150),
    "pier": ("b6b4ad", 0, 36), "beam": ("939593", 0, 40),
    "tile": ("cfcec6", 8, 97), "edge": ("eeeeea", 0, 72),
    "yellow": ("ffbc24", 0, 80), "red": ("bd263b", 16, 121),
    "seat": ("378fb4", 16, 123), "teal": ("3c7183", 72, 164),
    "lamp": ("fff9de", 0, 16), "green": ("44df96", 10, 50),
}
UV = {key: ((i+.5)/len(COLORS), .5) for i, key in enumerate(COLORS)}


def textures():
    TEX.mkdir(parents=True, exist_ok=True)
    for name in ("surface", "finish", "glass"):
        alpha = name == "glass"
        data = pack("<BBB9xHHBB", 0, 0, 2, 512, 32, 32 if alpha else 24, 8 if alpha else 0)
        row = bytearray()
        for color, metal, gloss in COLORS.values():
            rgb = bytes.fromhex(color) if name == "surface" else bytes((metal, gloss, 248))
            row.extend((bytes((180, 143, 81, 96)) if alpha else rgb[::-1])*32)
        (TEX / (name + ".tga")).write_bytes(data + row*32)


def cross(a, b):
    x, y, z = a
    i, j, k = b
    return y*k-z*j, z*i-x*k, x*j-y*i


def direction(a, b):
    length = dist(a, b)
    return tuple((j-i)/length for i, j in zip(a, b))


class Station:
    def __init__(self, lod):
        self.parts = {k: Mesh() for k in ("structure", "glass", "lights")}
        self.near, self.mid = lod == 0, lod < 2

    def panel(self, color, p, a, b, w, h):
        part = {"glass": "glass", "lamp": "lights"}.get(color, "structure")
        self.parts[part].panel(p, a, b, w, h, paint=UV.get(color, UV["teal"]))

    def box(self, color, x, y, z, w, d, h, axes=(X, Y, Z)):
        size = (w, d, h)
        for i, normal in enumerate(axes):
            j, k = (i+1)%3, (i+2)%3
            for s in (-1, 1):
                p = tuple(v+s*n*size[i]/2 for v, n in zip((x, y, z), normal))
                self.panel(color, p, tuple(s*n for n in axes[j]), axes[k], size[j], size[k])

    def beam(self, color, a, b, w, h=None):
        # Width is transverse to the vertical plane through the beam.
        u = direction(a, b)
        v = direction((0, 0, 0), cross(Z, u))
        self.box(color, *((i+j)/2 for i, j in zip(a, b)), dist(a, b), w, h or w,
                 (u, v, cross(u, v)))

    def structure(self):
        b = self.box
        # Deck and box girders. Split at all four stair wells.
        b("beam", 0, 0, 7.48, 120, 14.4, 1.04)
        for s in (-1, 1):
            b("pier", 0, 10.65*s, 8.14, 120, 1.5, 2.64)
            b("beam", 0, 3.3*s, 6.6, 120, 2.8, .72)
            b("pier", 0, 5.62*s, 8.73, 120, 3.16, 1.46)
            b("tile", 0, 5.62*s, P-.075, 120, 3.16, .15)
            b("tile", 0, 10.65*s, P-.075, 120, 1.5, .15)
            for x, length in ((0, 21.8), (-41.6, 36.8), (41.6, 36.8)):
                b("pier", x, 8.55*s, 8.14, length, 2.7, 2.64)
                b("tile", x, 8.55*s, P-.075, length, 2.7, .15)
            b("edge", 0, 4.23*s, P+.005, 120, .38, .018)
            b("yellow", 0, 4.55*s, P+.009, 120, .15, .023)
            b("yellow", 0, 6.34*s, P+.004, 120, .27, .013)
            b("ink", 0, 4.03*s, 9.16, 120, .04, .15)
            b("navy", 0, 11.42*s, 7.18, 120, .12, .45)
            b("trim", 0, 11.45*s, 8.42, 120, .16, 2.04)
            b("blue", 0, 11.54*s, 9.29, 120, .08, .26)
            if self.near:
                for i in range(-59, 60):
                    self.panel("beam", (i, 5.62*s, P+.002), X, Y, .012, 3.16)
                for y in (5.15, 5.9, 6.92):
                    self.panel("beam", (0, y*s, P+.0025), X, Y, 120, .012)
                for y in (6.25, 6.34, 6.43):
                    b("yellow", 0, y*s, P+.014, 120, .034, .01)
                for x in range(-58, 60, 2):
                    b("steel", x, 11.535*s, 8.28, .025, .02, 1.7)
                for z in (7.63, 8.1, 8.57, 9.04):
                    b("steel", 0, 11.54*s, z, 120, .025, .028)
            for x in (-54, -36, -24, -8, 8, 24, 36, 54):
                y = 3.4*s
                b("pier", x, y, 2.85, 1.65, 1.55, 6.1)
                b("beam", x, y, .34, 2.1, 2, .78)
                b("pier", x, y, 5.93, 2.3, 4.6, .62)
                if abs(x) > 24:
                    self.beam("pier", (x, 4*s, 4.2), (x, 9.7*s, 6.86), 1.5, .95)
                    b("pier", x, 8.25*s, 6.67, 1.9, 5.1, .56)
                if self.mid:
                    b("steel", x, y, 5.57, 1.8, 1.7, .12)
        for x in (-54, -36, -24, -8, 8, 24, 36, 54):
            b("pier", x, 0, 5.93, 2.26, 6.8, .60)

    def stairs(self, sx, sy):
        b, line = self.box, self.beam
        y = 8.55*sy
        rise = (P-.1)/3
        for i in range(3):
            start, z = 4+6.9*i, .1+rise*i
            end = start+5.4
            line("beam", (sx*start, y, z-.13), (sx*end, y, z+rise-.13), 2.68, .28)
            if self.near:
                for j in range(18):
                    x = sx*(start+.15+j*.3)
                    top = z+(j+1)*rise/18
                    b("tile", x, y, top-.105, .3, 2.56, .21)
                    b("steel", x-sx*.125, y, top, .048, 2.55, .008)
            if i < 2:
                b("tile", sx*(end+.75), y, z+rise-.15, 1.5, 2.68, .3)
            if self.mid:
                for side in (-1, 1):
                    yy = y+side*1.25
                    line("steel", (sx*start, yy, z+.92), (sx*end, yy, z+rise+.92), .067)
                    if i < 2:
                        b("steel", sx*(end+.75), yy, z+rise+.92, 1.5, .067, .067)
                    for j in range(5):
                        b("steel", sx*(start+j*1.35), yy, z+rise*j/4+.44, .06, .06, .96)
        if self.mid:
            for yy in (7.16, 9.94):
                b("steel", sx*17.05, sy*yy, P+1.06, 12.3, .075, .075)
                self.panel("glass", (sx*17.05, sy*yy, P+.52), X, Z, 12.3, .94)
                for i in range(9):
                    b("steel", sx*(10.9+1.53*i), sy*yy, P+.53, .07, .07, 1.06)
            b("steel", sx*10.9, y, P+1.06, .075, 2.8, .075)
            self.panel("glass", (sx*10.9, y, P+.52), Y, Z, 2.8, .94)
            b("yellow", sx*23.8, sy*7.94, P+.007, .28, 3, .017)

    def concourse(self):
        b = self.box
        b("tile", 0, 0, -.04, 52, 23, .28)
        for s in (-1, 1):
            for sx in (-1, 1):
                self.stairs(sx, s)
                x = sx*14.5
                b("beam", x, s*11.3, .55, 23, .25, .9)
                self.panel("glass", (x, s*11.3, 4), X, Z, 23, 6)
                b("navy", x, s*11.32, 5.3, 23, .24, .48)
                if self.mid:
                    for i in range(12):
                        b("steel", sx*(3+2*i), s*11.32, 3.54, .11, .22, 6.89)
                    for z in (2.7, 4.5, 6.12):
                        b("trim", x, s*11.32, z, 23, .2, .092)
                b("blue", sx*3.15, s*11.64, 2.16, .46, .54, 4.25)
                b("steel", sx*4.2, s*14.1, 2.08, .22, .22, 4.16)
                b("teal", sx*26, s*5.68, 3.5, .16, 11.36, 6.83)
                if self.mid:
                    for i in range(6):
                        b("trim", sx*26.1, s*(.48+2*i), 3.5, .08, .075, 6.83)
                if self.near:
                    for i in range(3):
                        xx = sx*(.67+1.32*i)
                        b("steel", xx, s*9.95, .59, .37, 1.6, .98)
                        b("ink", xx, s*9.95, 1.11, .39, 1.6, .09)
                        b("green", xx, s*10.65, 1.163, .25, .13, .026)
                    for i in range(2):
                        xx = sx*(4.9+i*1.28)
                        b("blue", xx, s*10.55, 1.04, 1.22, .76, 1.88)
                        b("ink", xx, s*10.15, 1.45, .88, .08, .62)
                        b("seat", xx, s*10.09, 1.48, .74, .042, .46)
                        b("steel", xx, s*10.05, .83, 1, .23, .18)
            # Recessed entry with an open central passage, fascia and shelter.
            b("tile", 0, s*13.2, -.05, 10.4, 3.4, .3)
            b("navy", 0, s*11.3, 5.45, 6, .32, 3)
            b("shell", 0, s*13.4, 4.16, 10.8, 4.6, .26)
            b("navy", 0, s*15.64, 4.18, 10.84, .22, 1.12)
            b("red", 0, s*15.77, 3.73, 10.86, .07, .18)
            b("lamp", 0, s*14.8, 4.01, 6, .25, .035)
            if self.mid:
                for x in range(-5, 6):
                    b("trim", x, s*13.4, 4.32, .09, 4.45, .08)
                for x in (-20, -12, -5, 0, 5, 12, 20):
                    b("lamp", x, s*5.8, 5.49, 2.8, .23, .07)
                b("yellow", 0, s*11.2, .103, .28, 7.3, .012)
                b("red", 0, s*8.1, 3.27, 6, .13, .15)
                b("navy", 0, s*8.1, 3.71, 6, .13, .76)
                for x in (-2.8, 2.8):
                    b("steel", x, s*8.1, 5.52, .065, .065, 2.94)

    def roof(self):
        b, line = self.box, self.beam
        # Curved white wings with a raised continuous clerestory over the tracks.
        def height(y):
            return 16.38-.017*y*y
        n = 10 if self.mid else 4
        for s in (-1, 1):
            for i in range(n):
                a, c = 2.4+i*1.01*10/n, 2.4+(i+1)*1.01*10/n
                line("shell", (0, s*a, height(a)), (0, s*c, height(c)), 122, .21)
                if self.near:
                    b("trim", 0, s*c, height(c)+.117, 122, .064, .055)
            b("blue", 0, s*12.5, height(12.5)-.03, 122, .19, .28)
            b("shell", 0, s*1.35, 16.85, 122.2, 2.7, .17)
            b("trim", 0, s*2.67, 16.84, 122.2, .14, .22)
            self.panel("glass", (0, s*2.45, 16.53), X, Z, 122, .51)
            # One continuous glass curtain with solid spandrels and mullions.
            self.panel("glass", (0, s*11.26, P+2.48), X, Z, 120, 3.94)
            b("steel", 0, s*11.26, P+.35, 120, .24, .7)
            b("blue", 0, s*11.28, P+3.7, 120, .2, .24)
            b("trim", 0, s*11.26, P+1.15, 120, .18, .12)
            if self.mid:
                for x in range(-60, 61, 2):
                    b("trim", x, s*11.26, P+2.54, .092, .17, 3.87)
                for z in (P+2.82, P+4.18):
                    b("steel", 0, s*11.27, z, 120, .12, .07)
                for x in (-60, 60):
                    b("steel", x, s*7.72, P+.58, .075, 7.22, .08)
                    b("steel", x, s*7.72, P+1.16, .075, 7.22, .08)
                    for j in range(8):
                        b("steel", x, s*(4.16+j), P+.58, .075, .08, 1.16)
            for x in range(-60, 61, 6):
                # Splayed blue blades, upper and lower truss chords.
                line("blue", (x, s*11.43, 7.22), (x, s*12.22, 13.71), .28, .23)
                b("blue", x, s*11.05, 11.64, .25, .22, 4.51)
                if not self.mid and abs(x) != 60:
                    continue
                line("blue", (x, s*11.46, 8.1), (x, s*11.04, 13.41), .18, .19)
                b("trim", x, s*2.46, 16.51, .14, .14, .6)
                for j in range(6):
                    y, end = j*2, (j+1)*2
                    z1, z2 = height(y), height(end)
                    line("blue", (x, s*y, z1-.74), (x, s*end, z2-.74), .18, .18)
                    line("trim", (x, s*y, z1-.19), (x, s*end, z2-.19), .22, .17)
                    for dy, z in ((y, z1), (end, z2)):
                        line("steel", (x, s*dy, z-.25), (x, s*(y+1), height(y+1)-.7), .077)
                if self.near:
                    for y in (4.86, 9.55):
                        top = height(y)-.78
                        b("steel", x, s*y, (top+13)/2, .043, .043, top-13)
            for y in (4.86, 9.55):
                b("navy", 0, s*y, 13, 119.7, .27, .17)
                b("lamp", 0, s*y, 12.9, 119.5, .17, .045)
            # Two horizontal station-name bands facing the street.
            b("navy", 0, s*12.01, 11.72, 16.8, .42, 1.86)
            b("red", 0, s*12.24, 10.94, 16.85, .08, .28)
            if self.mid:
                for x in (-7.95, 7.95):
                    b("trim", x, s*12.26, 11.83, .066, .05, 1.34)

    def furnishings(self, top=P, canopy=14.86, island=False, seats=None,
                    diagrams=(-45,-33,33,45)):
        if not self.mid:
            return
        b = self.box
        for s in (-1, 1):
            # Mirror the furniture from the outside of the track to its inside.
            def lateral(d):
                return s*(10-d if island else d)

            back = -s if island else s
            for x in (-48, -30, 0, 30, 48):
                # Passenger signs face both the train and the concourse.
                y = lateral(6.96)
                b("navy", x, y, top+2.85, 4.6, .15, .78)
                b("red", x, y, top+2.525, 4.61, .169, .132)
                for dx in (-1.88, 1.88):
                    b("steel", x+dx, y, (top+3.21+canopy)/2, .044, .044, canopy-top-3.21)
            if seats is None:
                seats = (-51, -39, -27, 27, 39, 51) if island else (-54, -39, -27, 0, 27, 39, 54)
            for x in seats:
                y = lateral(9.58)
                b("steel", x, y, top+.3, 3.42, .38, .12)
                for dx in (-1.21, 1.21):
                    b("ink", x+dx, y, top+.145, .14, .4, .29)
                if self.near:
                    for j in range(-2, 3):
                        xx = x+.68*j
                        b("seat", xx, y, top+.412, .641, .55, .11)
                        self.beam("blue", (xx, y+.21*back, top+.405),
                                  (xx, y+.36*back, top+.914), .641, .1)
                        b("trim", xx, y+.36*back, top+.914, .64, .11, .042)
                else:
                    b("seat", x, y, top+.42, 3.42, .56, .12)
                    b("blue", x, y+.29*back, top+.67, 3.42, .11, .53)
            if self.near:
                for x in diagrams:
                    # Platform route diagrams with interchange discs.
                    def board(d):
                        return s*(10.86-d if island else d)
                    b("navy", x, board(10.74), top+1.79, 3.54, .18, 1.32)
                    b("edge", x, board(10.64), top+1.7, 3.42, .04, 1.03)
                    b("red", x, board(10.61), top+1.74, 3.23, .038, .071)
                    for j in range(-6, 7):
                        xx = x+j*.25
                        b("ink", xx, board(10.58), top+1.74, .112, .038, .112)
                        b("edge", xx, board(10.55), top+1.74, .068, .03, .068)
                        b("steel", xx, board(10.61), top+1.74+.21*(-1)**j, .04, .04, .21)
                    for dx in (-1.45, 1.45):
                        b("steel", x+dx, board(10.73), top+.57, .09, .1, 1.14)
                # Door banks are shifted 0.8 m towards the interior on cab cars.
                for car in range(6):
                    centre = (car-2.5)*19.52 + (.8 if car == 0 else -.8 if car == 5 else 0)
                    for offset in (-6.9, -2.3, 2.3, 6.9):
                        x = centre+offset
                        for side in (-1, 1):
                            self.panel("edge", (x+side*.34, lateral(4.96), top+.005), X, Y, .45, .08)
                            self.panel("yellow", (x+side*.81, lateral(5.12), top+.007), X, Y, .08, .87)
                            self.panel("yellow", (x+side*1.06, lateral(5.515), top+.007), X, Y, .5, .08)


def build(lod):
    station = Station(lod)
    station.structure()
    station.concourse()
    station.roof()
    station.furnishings()
    return station.parts


if __name__ == "__main__":
    MESH.mkdir(parents=True, exist_ok=True)
    textures()
    for lod in range(3):
        for part, mesh in build(lod).items():
            mesh.save(f"{part}_lod{lod}", MESH)
            print(lod, part, len(mesh.indices)//3, "triangles")
