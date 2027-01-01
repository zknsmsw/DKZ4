"""Build the rail tunnel selector's concrete portal family. Local +X runs into the hill."""
from math import dist
from struct import pack

from build_elevated import Mesh, Station, UV, X, Z, direction
from build_third_rail import MESH, TEX
from build_tunnel import RADIUS, section

KINDS = ("single", "double", "left", "middle", "right")


def concrete():
    # A fully tileable material for the game's generated tunnel UVs. The
    # equipment atlas used inside stations would smear colours across the roof.
    import numpy as np
    n = 1024
    rng = np.random.default_rng(410)
    y,x = np.mgrid[:n,:n]
    light = rng.normal(0,5,(n,n))
    for scale, strength in ((4,3),(16,3),(64,4),(128,3)):
        tile = rng.normal(0,strength,(n//scale,n//scale))
        for u in (0,1):
            for v in (0,1):
                light += (tile[(y//scale+v)%len(tile),(x//scale+u)%len(tile)]
                          * abs(1-u-x%scale/scale)*abs(1-v-y%scale/scale))
    a,b = abs((x+128)%256-128),abs((y+128)%256-128)
    seam = np.minimum(a,b)
    light += np.where(seam<2,-48,np.where(seam<4,10,0))
    holes = np.hypot(a-28,b-28)
    light += np.where(holes<3,-50,np.where(holes<5,14,0))
    pixels = np.clip(light[:,:,None]+(139,141,140),0,255).astype(np.uint8)
    TEX.mkdir(exist_ok=True,parents=True)
    (TEX/"concrete.tga").write_bytes(pack("<BBB9xHHBB",0,0,2,n,n,24,0)+pixels.tobytes())


class Portal(Station):
    def __init__(self, kind, lod):
        super().__init__(lod)
        self.parts["concrete"] = Mesh()
        # Stock repeat end caps stop on the outermost track axes. The game
        # fills the gap between them with 5 m centres, independent of track count.
        offset = 2.5 if kind == "double" else 0
        left = kind not in ("right","middle")
        right = kind not in ("left","middle")
        lo = -offset-4.82 if right else (-2.5 if kind == "middle" else 0)
        hi = offset+4.82 if left else (2.5 if kind == "middle" else 0)
        mid, width = (lo+hi)/2, hi-lo
        b = self.box
        # Roof and lateral returns overlap the terrain cut back to x=8 m.
        b("ink",4.43,mid,8.38,7.14,width,.96)
        b("beam",0,mid,9.01,1.76,width,2.22)
        self.face(-.89,[(lo,7.90),(hi,7.90),(hi,10.12),(lo,10.12)])
        b("steel",0,mid,10.24,2.34,width,.28)
        b("ink",-.95,mid,9.84,.2,width,.16)
        b("red",-.95,mid,9.56,.19,width,.34)
        b("trim",-.93,mid,9.32,.15,width,.09)
        if kind in ("single","double"):
            # A short twin throat leaves room for the tracks to bend behind it.
            self.opening(-offset)
            if offset:
                self.opening(offset)
                self.pier(-.20,.20)
            self.badge()
        else:
            b("teal",-.95,mid,8.31,.18,width,.33)
        for s, enabled in ((1,left),(-1,right)):
            if not enabled:
                continue
            edge = offset+4.82
            jamb = offset+(RADIUS if kind in ("single","double") else 2.60)
            self.pier(s*jamb,s*edge,kind in ("left","right"))
            b("beam",0,s*(edge-.045),3.875,1.82,.09,8.05)
            b("beam",4.45,s*(edge-.52),4.04,7.10,1.04,8.38)
            b("pier",-.86,s*(edge-.44),5.04,.66,.81,10.38)
            b("steel",-.83,s*(edge-.44),10.35,.92,1.02,.30)
            b("ink",-1.2,s*(edge-.44),.48,.18,.83,1.26)
            b("teal",-1.2,s*(edge-.44),4.72,.12,.31,7.22)
            if self.mid:
                b("ink",-1.28,s*(edge-.44),5.48,.14,.46,1.85)
                b("lamp",-1.365,s*(edge-.44),5.48,.05,.21,1.54)
                for k in range(3):
                    b("steel",2.0+k*2,s*(edge-1.09),3.3,.13,.12,6.62)
                    b("lamp",2.0+k*2,s*(edge-1.17),4.8,.8,.08,.16)

    def face(self, x, points, color=None, back=False):
        mesh = self.parts["structure" if color else "concrete"]
        start = len(mesh.vertices)
        normal = 1 if back else -1
        for y,z in points[::normal]:
            uv = UV[color] if color else (normal*y/8,z/8)
            mesh.vertices.append(((x,y,z),uv,(normal,0,0),(0,normal,0,1)))
        mesh.indices.extend(start+i for i in (0,1,2,0,2,3))

    def pier(self, a,b,open_side=False):
        lo,hi = sorted((a,b))
        # The inside faces of the short piers are part of the arch returns.
        if open_side:
            self.box("beam",0,(lo+hi)/2,3.875,1.8,hi-lo,8.05)
        else:
            self.face(.90,[(lo,-.15),(hi,-.15),(hi,7.9),(lo,7.9)],"ink",True)
            self.box("beam",0,(lo+hi)/2,-.075,1.8,hi-lo,.15)
        self.face(-.91,[(lo,0),(hi,0),(hi,7.9),(lo,7.9)])

    def opening(self, y):
        b = self.box
        inner, outer = section(),section(.17)
        for i,(a,c) in enumerate(zip(inner,inner[1:])):
            d,e = outer[i:i+2]
            def shift(points):
                return [(y+dy,h) for dy,h in points]
            self.face(-1.18,shift([a,d,e,c]),"trim")
            if i not in (0,len(inner)-2):
                fill = shift([a,(a[0],7.9),(c[0],7.9),c])
                self.face(-.91,fill)
                self.face(.90,fill,"ink",True)
            for f,g,axis,center,length,tint in (
                    (a,c,X,-.14,2.08,"ink"),(d,e,(-1,0,0),-1.045,.27,"steel")):
                self.panel(tint,(center,y+(f[0]+g[0])/2,(f[1]+g[1])/2),
                           axis,(0,*direction(f,g)),length,dist(f,g))
        for s in (-1,1):
            pos = y+s*(RADIUS+.09)
            b("ink",-1.22,pos,1.76,.075,.158,3.5)
            if self.mid:
                for j in range(7):
                    b("yellow",-1.27,pos,.44+.36*j,.04,.14,.18)
                b("lamp",-1.275,pos,3.19,.05,.11,.44)
        # A louvred ventilation grille over each bore.
        b("steel",-.98,y,6.63,.15,3.91,1.29)
        b("ink",-1.07,y,6.63,.07,3.74,1.13)
        if self.mid:
            for k in range(-3,4):
                b("teal",-1.14,y,6.63+k*.15,.13,3.67,.066)
            for k in (-1,1):
                b("steel",-1.20,y+k*.89,6.63,.07,.06,1.16)
        if self.near:
            for s in (-1,1):
                for k in range(4):
                    b("steel",-.945,y+s*1.55,5.45+k*.12,.05,.23,.048)

    def badge(self):
        # White M on a red enamel plaque, readable at track-builder scale.
        b = self.box
        b("ink",-1,0,8.50,.21,2.02,1.55)
        b("red",-1.13,0,8.50,.08,1.88,1.41)
        for s in (-1,1):
            b("edge",-1.20,s*.55,8.5,.08,.19,.98)
            # Flush mitres avoid z-fighting at the three joins of the letter.
            self.face(-1.24,[(s*.455,8.74),(s*.455,8.99),(0,8.53),(0,8.28)][::s],"edge")


if __name__ == "__main__":
    folder = MESH/"portal"
    folder.mkdir(exist_ok=True,parents=True)
    concrete()
    for kind in KINDS:
        for lod in range(3):
            for label,mesh in Portal(kind,lod).parts.items():
                if mesh.indices:
                    mesh.save(f"{kind}_{label}_lod{lod}",folder)
