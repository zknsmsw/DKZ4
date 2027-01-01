"""Single-track lining and the matching underground station end walls (metres)."""
from math import cos, dist, pi, sin
from struct import pack

from build_elevated import COLORS, Station, UV, X, Z, direction
from build_third_rail import MESH, TEX

RADIUS, SPRING, RISE = 2.30, 3.40, 1.96


def section(offset=0):
    # Start on the conductor side. Use identical facets at every LOD and joint.
    arc = [((RADIUS+offset)*cos(i*pi/16), SPRING+(RISE+offset)*sin(i*pi/16))
           for i in range(17)]
    return [(RADIUS+offset, 0), *arc, (-RADIUS-offset, 0)]


def textures():
    import numpy as np
    # A two-metre precast ring, measured continuously from foot to foot.
    # Identical swatches at both ends also tolerate a flipped V convention.
    w, h = 256, 1024
    y, x = np.mgrid[:h, :w]
    u, v = (x+.5)/w, (y+.5-64)/896
    rng = np.random.default_rng(410)
    grain = rng.normal(0, 4.5, x.shape)
    for scale, amplitude in ((4, 3), (16, 4), (32, 3)):
        noise = rng.normal(0, amplitude, (h//scale, w//scale))
        fx, fy = x/scale, y/scale
        grain += sum(noise[(y//scale+j) % len(noise), (x//scale+i) % noise.shape[1]]
                     * abs(1-i-fx%1)*abs(1-j-fy%1) for i in (0,1) for j in (0,1))
    # Dark expansion joints, pale arrises and paired recessed fasteners.
    seam = np.minimum(np.minimum(u, 1-u)*2, abs((v*8+.5)%1-.5)*1.7)
    grain += np.where(seam < .011, -60, np.where(seam < .025, 15, 0))
    d = np.hypot((np.minimum(u,1-u)-.088)*2, (abs((v*8+.5)%1-.5)-.13)*1.7)
    grain += np.where(d < .024, -63, np.where(d < .04, -24, 0))
    grain -= 39*np.exp(-np.maximum(0,np.minimum(v,1-v))*11)
    grain -= 18*np.exp(-((v-.5)*6)**2)
    for name, base in (("lining", (149,149,143)), ("lining_finish", (0,38,235))):
        rgb = np.empty((h,w,3), dtype=np.uint8)
        rgb[:] = base
        if name == "lining":
            rgb[:] = np.clip(grain[:,:,None]+base, 0, 255)
        for i, (color, metal, gloss) in enumerate(COLORS.values()):
            rgb[:64,i*16:(i+1)*16] = (list(bytes.fromhex(color)) if name == "lining"
                                      else (metal,gloss,248))
        rgb[960:] = rgb[:64]
        header = pack("<BBB9xHHBB", 0, 0, 2, w, h, 24, 0)
        (TEX / (name+".tga")).write_bytes(header+rgb[:,:,::-1].tobytes())


def lining(length, lod):
    part = Station(lod)
    b = part.box
    short = length < 1
    mesh = part.parts["structure"]
    # A narrow cable bench, drainage channel, safety stripe and service pipes.
    b("ink",0,0,.072,length,4.60,.144)
    for s in (-1,1):
        b("beam",0,s*2.14,.39,length,.32,.54)
        b("steel",0,s*2.13,.67,length,.34,.055)
        if not part.mid:
            continue
        b("yellow",0,s*2.02,.701,length,.055,.007)
        b("ink",0,s*2.26,1.15,length,.10,.43)
        for z in (1.02,1.15,1.28):
            b("steel",0,s*2.18,z,length,.074,.063)
    if part.mid:
        b("red",0,2.22,2.03,length,.088,.085)
        b("steel",0,-2.22,2.11,length,.066,.06)
        # Cable clamps and guarded wall lamps, alternating on long straights.
        for i in range(max(1,int(length/2))):
            x = 0 if short else -length/2+1+2*i
            if part.near and not short:
                for s in (-1,1):
                    b("ink",x,s*2.25,1.68,.075,.11,1.58)
                    for z in (.935,1.37,2.0):
                        b("trim",x,s*2.19,z,.049,.19,.04)
                b("yellow",x,2.22,2.03,.125,.10,.095)
            if i%2 == 0:
                s = 1 if i%4 == 0 else -1
                size = .15 if short else min(1.24, length*.4)
                b("ink",x,s*2.244,3.14,size+.14,.13,.24)
                b("lamp",x,s*2.15,3.14,size,.085,.112)
                if part.near and not short:
                    b("trim",x,s*2.195,3.265,size+.16,.21,.028)
                    for dx in (-.43,.43):
                        b("steel",x+dx*size,s*2.1,3.14,.032,.024,.184)
    # Constant UVs for the fittings. Lamps use the station emissive material.
    mesh.vertices = [(p,(uv[0],.96875),n,t) for p,uv,n,t in mesh.vertices]
    profile = section()
    perimeter = sum(dist(a,b) for a,b in zip(profile,profile[1:]))
    walked = 0
    for a, c in zip(profile,profile[1:]):
        span = dist(a,c)
        mesh.panel((0,(a[0]+c[0])/2,(a[1]+c[1])/2),X,(0,*direction(a,c)),length,span)
        for j in range(-4,0):
            p,uv,n,t = mesh.vertices[j]
            mesh.vertices[j] = (p,(uv[0]*length/2, .0625+(walked+uv[1]*span)/perimeter*.875),n,t)
        walked += span
    # TF2 can join long rigid pieces at an angle too. At each end cover
    # half the outer wedge at R=44 m, plus room for spacing and pitch.
    # Stagger the two sleeves in depth, so straight joints never share a plane.
    extra = .12 + .03*length
    for sign in (-1,1):
        backing = section(.035+sign*.009)
        center = sign*(length/2+(extra-.14)/2)
        for a,c in zip(backing,backing[1:]):
            mesh.panel((center,(a[0]+c[0])/2,(a[1]+c[1])/2),X,(0,*direction(a,c)),
                       extra+.14,dist(a,c),paint=(UV["beam"][0],.96875))
        mesh.panel((center,0,.09),X,(0,1,0),extra+.14,4.7,paint=(UV["ink"][0],.96875))
    return mesh, part.parts["lights"]


def station_end(station, end):
    """Close the entire end plane except for the two exact lining profiles."""
    b, z = station.box, station.z
    island = station.island
    axis, width, top = (7.5,10.6,7.06) if island else (2.5,11.25,5.70)
    frame = .16
    def wall(a,c):
        b("steel",end*59.94,(a+c)/2,z+top/2,.12,c-a,top)
    wall(-axis+RADIUS+frame, axis-RADIUS-frame)
    face = station.parts["structure"]
    for s in (-1,1):
        y = s*axis
        wall(*sorted((s*(axis+RADIUS+frame),s*width)))
        def quad(color, x, points):
            # Counter-clockwise in the YZ plane on the west end.
            start = len(face.vertices)
            for dy,h in points[::-end]:
                face.vertices.append(((end*x,y+dy,z+h),UV[color],(-end,0,0),(0,-end,0,1)))
            face.indices.extend(start+i for i in (0,1,2,0,2,3))
        inner, outer = section(), section(frame)
        for i,(a,c) in enumerate(zip(inner,inner[1:])):
            d,e = outer[i:i+2]
            quad("pier",59.78,[a,d,e,c])
            if i not in (0,len(inner)-2):
                quad("steel",59.88,[d,(d[0],top),(e[0],top),e])
            for path,sign in ((inner,1),(outer,-1)):
                f,g = path[i:i+2]
                station.panel("ink" if sign==1 else "beam",
                              (end*59.89,y+(f[0]+g[0])/2,z+(f[1]+g[1])/2),
                              (sign,0,0),(0,*direction(f,g)),.22,dist(f,g))
        if station.mid:
            for side in (-1,1):
                post = y + side*(RADIUS+frame/2)
                b("ink",end*59.757,post,z+2.42,.04,.14,1.72)
                for j in range(5):
                    b("yellow",end*59.73,post,z+1.72+j*.26,.024,.124,.13)
                b("lamp",end*59.727,post,z+3.09,.04,.09,.26)


if __name__ == "__main__":
    folder = MESH / "tunnel"
    folder.mkdir(parents=True, exist_ok=True)
    TEX.mkdir(parents=True, exist_ok=True)
    textures()
    for length in (2,4,8,16,2/3):
        name = "sleeper" if length < 1 else f"{length}m"
        for lod in range(3):
            for label, mesh in zip(("lining","lights"),lining(length,lod)):
                if mesh.indices:
                    mesh.save(f"{name}_{label}_lod{lod}",folder)
