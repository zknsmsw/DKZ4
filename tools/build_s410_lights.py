"""Rebuild the additional S410 meshes and light maps. Python 3, no dependencies."""
from math import cos, sin, pi, exp, hypot
from pathlib import Path
from struct import pack

ROOT = Path(__file__).resolve().parents[1] / "res"
SUB = "vehicle/train/bj_dkz4_s410"
MESH = ROOT / "models/mesh" / SUB
TEX = ROOT / "textures/models" / SUB
DARK = (2.5 / 16, 5.5 / 16)  # paint.tga, black trim


class Mesh:
    def __init__(self):
        self.vertices = []
        self.indices = []

    def panel(self, center, right, up, width, height, radius=0, paint=None):
        """A flat lens. right cross up points toward the viewer."""
        x, y, z = right
        a, b, c = up
        normal = (y*c-z*b, z*a-x*c, x*b-y*a)
        base = len(self.vertices)
        for i, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
            samples = 4 if width == height == 2*radius else (5 if radius else 1)
            for j in range(samples):
                angle = pi/2 * (i+j/4)
                dx = sx*(width/2-radius) + radius*cos(angle)
                dy = sy*(height/2-radius) + radius*sin(angle)
                point = tuple(o+dx*r+dy*u for o, r, u in zip(center, right, up))
                uv = paint or (0.5+dx/width, 0.5+dy/height)
                self.vertices.append((point, uv, normal, (*right, 1)))
        for k in range(base+2, len(self.vertices)):
            self.indices.extend((base, k-1, k))

    def save(self, name, directory=MESH):
        blob = bytearray()
        attrs, indices = [], []
        for key, values in zip(("position", "uv0", "normal", "tangent"), zip(*self.vertices)):
            n = len(values[0])
            buf = b"".join(pack(f"<{n}f", *v) for v in values)
            attrs.append(f"    {key} = {{ numComp = {n}, count = {len(buf)}, offset = {len(blob)} }}")
            blob.extend(buf)
        for key in ("position", "uv0", "normal", "tangent"):
            buf = pack(f"<{len(self.indices)}I", *self.indices)
            indices.append(f"    {key} = {{ count = {len(buf)}, offset = {len(blob)} }}")
            blob.extend(buf)
        text = ("function data()\nreturn {\n  subMeshes = { { indices = {\n" +
                ",\n".join(indices) + "\n  } } },\n  vertexAttr = {\n" +
                ",\n".join(attrs) + "\n  }\n}\nend\n")
        (directory / (name+".msh")).write_bytes(text.encode())
        (directory / (name+".msh.blob")).write_bytes(blob)


def light_map(name, pixel, w=128, h=128):
    # Uncompressed 24-bit TGA, lower-left origin. Emissive intensity is in the MTL.
    data = bytearray(pack("<BBB9xHHBB", 0, 0, 2, w, h, 24, 0))
    for row in range(h):
        for col in range(w):
            rgb = pixel((col+.5)/w, (row+.5)/h)
            data.extend(round(min(1, max(0, v))*255) for v in reversed(rgb))
    (TEX / (name+".tga")).write_bytes(data)


def halogen(u, v):
    r = hypot((u-.5)*2, (v-.5)*2)
    reflector = (.35 + .21*cos(24*r)**2 + .10*cos(42*u)**2) * exp(-1.4*r*r)
    intensity = .12 + reflector + .8*exp(-10*r*r)
    return intensity, intensity*.89, intensity*.68


def led(u, v):
    r = hypot((u*9) % 1 - .5, (v*7) % 1 - .5)
    return .38 + .62*exp(-7*r*r), .075*exp(-13*r*r), .016


def cab():
    # Covers lie on x + 0.1168 z = 9.7044, coarse LOD trim reaches 9.7071.
    for name, y, w, h, radius in (("halogen", .839, .161, .121, .043),
                                  ("tail_led", 1.047, .159, .114, .015)):
        lens = Mesh()
        for side in (-1, 1):
            lens.panel((9.709-.1168*1.685, side*y, 1.685),
                       (0, 1, 0), (-.116, 0, .99325), w, h, radius)
        lens.save(name)
    light_map("halogen", halogen)
    light_map("tail_led", led)


def door_lights():
    # The body already has a red-over-amber pair at the centre window.
    # Slide only the upper light through the body skin when it is on.
    outer = Mesh()
    outer.panel((0, 1.331, 3.084), (-1, 0, 0), (0, -.05, .99875), .03, .03, .015)
    outer.save("door_outer")

    light_map("door_red", lambda u, v: (.74+.26*sin(pi*v), .032, .012), 16, 16)


def indicators():
    # Pre-warning pulses follow the recording. The doors move from 1750 to 3170 ms.
    # TF2 holds the final transform while the doors are open.
    folder = ROOT / "models/animation" / SUB
    movement = .0285
    for action in ("open", "close"):
        opening = action == "open"
        keys = [(0, not opening)]
        for start, end in [(40, 580), (770, 1180), (1350, 1570),
                           (1750, 2020), (2250, 2520), (2750, 3020)]:
            if start != 40 or opening:
                keys.extend([(start-5, False), (start, True)])
            keys.extend([(end, True), (end+5, False)])
        if opening:
            keys.append((3165, False))
        keys.append((3170, opening))
        times = ", ".join(str(t) for t, _ in keys)
        rows = ",\n".join("    { 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, %g, 0, 1 }"
                          % (movement if on else 0) for _, on in keys)
        text = ("function data()\nreturn {\n  times = { " + times +
                " },\n  transfs = {\n" + rows + "\n  }\n}\nend\n")
        (folder / f"{action}_door_outer.ani").write_bytes(text.encode())


def screens():
    for name, w, h in (("cab_screen", .536, .164), ("saloon_screen", .76, .121)):
        board = Mesh()
        board.panel((0, 0, 0), (0, 1, 0), (0, 0, 1), w, h, paint=DARK)
        board.save(name)


if __name__ == "__main__":
    cab()
    door_lights()
    indicators()
    screens()
