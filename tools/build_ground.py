"""Sihui-inspired ground island station. Reuses the S410 swatches and fixtures."""
from build_elevated import Station, MESH, X, Y, Z, textures

P, H = 1.61, 7.0   # platform floor and cross-track concourse


class Ground(Station):
    def island(self):
        b = self.box
        b("beam", 0, 0, .62, 120, 11.56, 1.48)
        b("tile", 0, 0, P-.125, 120, 11.92, .25)
        for s in (-1, 1):
            b("ink", 0, s*5.79, 1.16, 120, .08, .15)
            b("edge", 0, s*5.77, P+.005, 120, .38, .018)
            b("yellow", 0, s*5.45, P+.009, 120, .15, .023)
            b("yellow", 0, s*3.66, P+.004, 120, .27, .013)
            if self.near:
                for j in range(1, 8):
                    self.panel("beam", (0, s*j*.75, P+.002), X, Y, 120, .012)
                for d in (-.09, 0, .09):
                    b("yellow", 0, s*(3.66+d), P+.014, 120, .034, .01)
                b("yellow", s*15.5, 0, P+.007, .28, 7.25, .017)
            if self.mid:
                for z in (.53, 1.1):
                    b("steel", s*59.9, 0, P+z, .076, 11.72, .076)
                for j in range(-5, 6):
                    b("steel", s*59.9, j*1.16, P+.55, .075, .075, 1.1)
        if self.near:
            for i in range(-59, 60):
                self.panel("beam", (i, 0, P+.0025), X, Y, .012, 11.92)
        # Columns stop outside the stair approaches. Back-to-back seats in between.
        for x in range(-60, 61, 6):
            if abs(x) < 18:
                continue
            b("shell", x, 0, 3.88, .63, .9, 4.54)
            b("steel", x, 0, 1.94, .74, 1, .66)
            b("red", x, 0, 4.21, .68, .95, .21)
            b("beam", x, 0, 5.93, .9, 20.8, .45)
            if self.mid:
                for s in (-1, 1):
                    self.beam("trim", (x,s*.4,4.95), (x,s*2.3,5.75), .27,.23)
        for s in (-1, 1):
            for y in (2.54, 5.21):
                b("steel", 0, s*y, 5.59, 119.8, .33, .22)
                b("lamp", 0, s*y, 5.46, 119.6, .2, .05)
            # Trackside wall panels and clerestory windows.
            b("pier", 0, s*10.5, 1.09, 120, .38, 2.36)
            b("red", 0, s*10.5, 2.25, 120, .43, .21)
            self.panel("glass", (0, s*10.5, 4.25), X, Z, 120, 3.8)
            for x in range(-60, 61, 3 if self.mid else 6):
                b("shell", x, s*10.5, 3.1, .17, .47, 6.2)
            b("trim", 0, s*10.5, 4.94, 120, .19, .11)
            for x in (-40, 40):
                b("shell", x, s*10.52, 5.84, 40, .44, .68)
                b("red", x, s*10.79, 5.57, 40, .13, .14)
            # Long, low slab roofs to either side of the tall central booking hall.
            b("trim", s*40, 0, 6.35, 40, 22, .4)
            b("shell", s*60, 0, 6.13, .32, 22.1, .85)
            b("red", s*60.17, 0, 5.89, .07, 22.1, .18)
            for y in (-10.98, 10.98):
                b("shell", s*40, y, 6.38, 40, .2, .52)
            if self.mid:
                for i in range(-10, 11):
                    b("steel", s*40, i, 6.58, 40, .047, .067)
                for i in range(4):
                    x = s*(25+i*10)
                    b("steel", x, 0, 6.67, 7.6, 3.2, .26)
                    b("teal", x, 0, 6.82, 7.42, 3.02, .07)
                    for j in range(-3, 4):
                        b("trim", x+j, 0, 6.88, .07, 3.05, .1)
        self.furnishings(top=P, canopy=6.2, island=True)

    def stairs(self, sx, y, width, bottom, run, steps):
        # Two flights with a level landing. Ascend towards the centre of the hall.
        b, line = self.box, self.beam
        rise = (H-bottom)/2
        for i in (0, 1):
            start = 2+i*(run+1.5)
            end = start+run
            z = H-rise*i
            line("pier", (sx*start,y,z-.14), (sx*end,y,z-rise-.14), width,.28)
            if i == 0:
                b("tile", sx*(end+.75), y, z-rise-.16, 1.5, width, .32)
            if self.near:
                for j in range(steps):
                    x = sx*(start+(j+.5)*run/steps)
                    h = z-rise*j/steps
                    b("tile", x, y, h-.103, run/steps, width-.06, .206)
                    b("steel", x+sx*.12, y, h, .046, width-.06, .01)
            if self.mid:
                for side in (-1, 1):
                    yy = y+side*(width/2-.08)
                    line("steel", (sx*start,yy,z+.96), (sx*end,yy,z-rise+.96), .07)
                    for j in range(5):
                        b("steel", sx*(start+run*j/4), yy, z-rise*j/4+.48, .061,.061,.96)
                    if i == 0:
                        b("steel", sx*(end+.75), yy, z-rise+.96, 1.5,.07,.07)
        if self.mid:
            for side in (-1, 1):
                yy = y+side*width/2
                b("steel", sx*6.6, yy, H+1.1, 9.2,.07,.07)
                self.panel("glass", (sx*6.6, yy, H+.56), X, Z, 9.2, 1.03)
                for j in range(9):
                    b("steel", sx*(2+1.15*j), yy, H+.55, .07,.07,1.1)
            b("steel", sx*11.2, y, H+1.1, .07,width,.07)
            self.panel("glass", (sx*11.2,y,H+.56), Y, Z, width,1.03)

    def hall(self):
        b = self.box
        # Continuous upper floor around six openings. Keep the track envelope clear.
        def deck(x, y, w, d):
            b("beam", x,y,6.59,w,d,.58)
            b("tile", x,y,6.94,w,d,.12)
        for x, w in ((0,4), (-15.6,8.8), (15.6,8.8)):
            deck(x,0,w,38)
        for sx in (-1, 1):
            self.stairs(sx, 0, 3.6, P, 5.25, 16)
            for s in (-1, 1):
                deck(sx*6.6,s*7.9,9.2,12.2)
                deck(sx*6.6,s*17.95,9.2,2.1)
                self.stairs(sx, s*15.45, 2.9, .1, 6.15, 20)
                # Street landing and four entrance porticoes.
                x = sx*17.3
                b("tile", x,s*21,-.07,5.6,4,.34)
                b("navy", x,s*20.6,3.68,5.95,3.8,.44)
                b("red", x,s*22.53,3.56,6,.09,.17)
                b("lamp", x,s*21.4,3.44,3.6,.23,.05)
                for dx in (-2.45, 2.45):
                    b("steel", x+dx,s*21.84,1.74,.21,.21,3.48)
                b("navy", x,s*19.12,4.78,5.4,.26,1.6)
                b("red", x,s*19.27,4.1,5.43,.06,.23)
                if self.mid:
                    b("yellow", x,s*19.24,.105,.25,7.5,.014)
                    for j in range(6):
                        b("trim", x+sx*(j-2.5),s*20.7,3.94,.065,3.51,.085)
            self.panel("glass", (sx*19.8,0,9.18), Y,Z,38,4.36)
            for i in range(-9, 10):
                b("trim", sx*19.8, i*2,9.2,.2,.11,4.4)
        for s in (-1, 1):
            b("tile", 0,s*14.85,-.05,40,8.3,.3)
            b("pier", 0,s*19,1.04,29,.35,2.13)
            self.panel("glass", (0,s*19,4.2), X,Z,29,4.2)
            b("shell", 0,s*19,6.53,40,.52,.95)
            self.panel("glass", (0,s*18.92,9.16), X,Z,40,4.32)
            for x in range(-20,21,2):
                if abs(x) <= 14 or abs(x) == 20:
                    b("shell", x,s*18.96,3.24,.27,.45,6.52)
                b("trim", x,s*18.95,9.18,.11,.24,4.36)
            for z in (8.1,10.34):
                b("trim", 0,s*18.95,z,40,.24,.11)
            b("red", 0,s*19.3,6.45,40.2,.18,.31)
            b("navy", 0,s*19.28,8.91,14,.45,2.2)
            b("red", 0,s*19.54,8.01,14.1,.09,.27)
            for sx in (-1,1):
                b("teal", sx*19.94,s*14.85,3.2,.23,8.3,6.4)
                for x in (4, 12, 19):
                    b("shell", sx*x,s*11.12,3.24,.55,.66,6.4)
                    col = sx*(6 if x == 4 else x)
                    b("steel", col,s*11.12,9.08,.42,.55,4.16)
                    b("red", col,s*11.12,8.8,.45,.58,.14)
                if self.mid:
                    for j in range(4):
                        x = sx*(.7+1.37*j)
                        b("steel", x,s*10.55,H+.51,.34,1.84,1.02)
                        b("ink", x,s*10.55,H+1.06,.36,1.86,.1)
                        b("green", x,s*11.34,H+1.12,.19,.15,.03)
                    for j in range(3):
                        x = sx*(13.1+1.35*j)
                        b("red", x,s*17.98,H+.99,1.26,.82,1.98)
                        b("ink", x,s*17.53,H+1.44,.94,.09,.67)
                        b("teal", x,s*17.47,H+1.44,.82,.05,.54)
                        b("trim", x,s*17.39,H+.89,1,.35,.19)
            for y in (4, 13):
                b("lamp", 0,s*y,10.76,35.5,.26,.09)
            b("navy", 0,s*8.5,9.94,6,.16,.84)
            b("red", 0,s*8.5,9.56,6.02,.18,.09)
            for x in (-2.5,2.5):
                b("steel", x,s*8.5,11.84,.06,.06,3.04)
            if self.near:
                b("yellow", 0,s*10.74,H+.005,.24,9.4,.014)
                b("yellow", s*1.53,0,H+.005,.26,3.72,.014)
                for j in range(1,20):
                    if j > 11:
                        self.panel("beam", (s*j,0,H+.002), X,Y,.012,3.55)
                    for sy in (-1,1):
                        self.panel("beam",(s*j,sy*7.9,H+.002),X,Y,.012,12.2)
                for j in range(2,14):
                    self.panel("beam", (0,s*j,H+.0025),X,Y,40,.012)

    def roof(self):
        b = self.box
        for s in (-1,1):
            b("shell", s*13.25,0,11.34,14.5,40,.44)
            b("steel", s*20.5,0,11.36,.12,40,.52)
            b("shell", 0,s*20,11.31,41,.19,.62)
            b("red", 0,s*20.11,11.22,41,.08,.16)
            if self.mid:
                for i in range(14):
                    b("trim", s*(6.5+i),0,11.6,.065,40,.08)
                for y in (-12,0,12):
                    b("steel", s*15,y,11.92,4,3,.72)
                    b("shell", s*15,y,12.33,4.25,3.25,.14)
                    for j in range(5):
                        b("ink", s*15,y,11.71+j*.1,4.04,3.03,.045)
        # Shallow barrel skylight along the crossing above the stairs.
        def arc(x):
            return 13.55-.052*x*x
        segments = 12 if self.mid else 6
        for j in range(segments):
            a, c = -6+12*j/segments, -6+12*(j+1)/segments
            self.beam("teal", (a,0,arc(a)), (c,0,arc(c)), 40,.18)
            for y in range(-20,21,4 if self.mid else 20):
                self.beam("shell", (a,y,arc(a)), (c,y,arc(c)), .23,.34)
            for s in (-1,1):
                h = min(arc(a),arc(c))-11.55
                self.panel("glass", ((a+c)/2,s*19.85,11.55+h/2), X,Z,c-a,h)
                b("trim", a,s*19.88,(arc(a)+11.5)/2,.08,.12,arc(a)-11.5)


if __name__ == "__main__":
    MESH.mkdir(parents=True, exist_ok=True)
    textures()
    for lod in range(3):
        station = Ground(lod)
        station.island()
        station.hall()
        station.roof()
        for part, mesh in station.parts.items():
            mesh.save(f"ground_{part}_lod{lod}", MESH)
            print(lod, part, len(mesh.indices)//3, "triangles")
