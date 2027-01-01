"""Line 1 stations. Coordinates are in metres relative to the street surface."""
from math import cos, pi, sin
from build_elevated import MESH, Station, X, Y, Z
from build_tunnel import station_end


class Subway(Station):
    def __init__(self, lod, island):
        super().__init__(lod)
        self.island = island
        self.z = -15 if island else -10
        self.p = self.z+1.61

    def platform(self):
        b, p, z = self.box, self.p, self.z
        island = self.island
        width = 10.6 if island else 11.25
        b("ink", 0,0,z-.2,120,width*2,.4)
        if island:
            b("beam", 0,0,z+.65,120,11.65,1.46)
            b("tile", 0,0,p-.125,120,11.92,.25)
        else:
            b("shell", 0,0,z+5.86,120,22.6,.37)
        for s in (-1,1):
            def y(d):
                return s*(10-d if island else d)
            if not island:
                b("beam",0,s*7.7,z+.65,120,7.04,1.46)
                b("tile",0,s*7.62,p-.125,120,7.16,.25)
            b("edge",0,y(4.23),p+.005,120,.38,.018)
            b("yellow",0,y(4.55),p+.009,120,.15,.023)
            b("yellow",0,y(6.34),p+.004,120,.27,.013)
            b("ink",0,y(4.17),p-.54,120,.08,.18)
            if self.near:
                for d in (-.09,0,.09):
                    b("yellow",0,y(6.34+d),p+.014,120,.034,.01)
                for j in range(1,8):
                    self.panel("beam",(0,y(4.45+j*.78),p+.002),X,Y,120,.012)
                for x in range(-59,60):
                    self.panel("beam",(x,y(7.02),p+.0025),X,Y,.012,5.94)
            station_end(self,s)
            for sy in (-1,1):
                if not self.mid:
                    continue
                b("ink",s*59.8,sy*(2.6 if island else 8.1),p+1.2,.16,1.26,2.4)
                b("green",s*59.7,sy*(2.6 if island else 8.1),p+2.6,.06,.64,.19)
        self.furnishings(p,z+(6.04 if island else 5.7),island,
                         (-54,-28,-19,19,28,54) if island else (-55,-38,-21,21,38,55),
                         (-49,-23,23,49) if island else ())

    def wall(self, s):
        b, p = self.box, self.p
        island = self.island
        y = 10.6 if island else 11.2
        # Continuous tiled walls opposite the island; side entrances cut through the back walls.
        for x,w in ([(0,120)] if island else [(-31.5,57),(31.5,57)]):
            b("shell",x,s*y,p+1.48,w,.34,6.32)
            b("steel",x,s*(y-.2),p-.43,w,.12,1.6)
            b("red" if island else "teal",x,s*(y-.21),p+2.52,w,.12,.24)
            b("ink",x,s*(y-.21),p+.37,w,.12,.14)
            if self.near:
                for i in range(1,8):
                    b("pier",x,s*(y-.177),p+i*.375,w,.02,.013)
                for j in range(int(w)):
                    b("pier",x-w/2+j,s*(y-.177),p+1.45,.016,.02,2.88)
        for x in ((-48,-24,0,24,48) if island else (-52,-28,-12,12,28,52)):
            b("navy",x,s*(y-.24),p+1.81,5.62,.11,1.08)
            b("red",x,s*(y-.3),p+1.36,5.64,.032,.15)
        if self.mid:
            for j,x in enumerate((-54,-42,-36,-30,-18,-12,-6,6,12,18,30,36,42,54)
                                 if island else (-46,-40,-34,-23,-17,-6,6,17,23,34,40,46)):
                # Original framed city panoramas, layered from a small common palette.
                b("steel",x,s*(y-.245),p+1.48,4.6,.17,1.91)
                b("edge",x,s*(y-.34),p+1.48,4.45,.035,1.77)
                b("teal" if j%2 else "seat",x,s*(y-.37),p+1.48,4.29,.032,1.61)
                b("lamp",x,s*(y-.405),p+2.29,4.26,.044,.042)
                if self.near:
                    for k in range(14):
                        h = .22+((j*29+k*37)%17)*.058
                        b("navy" if k%2 else "ink",x+(k-6.5)*.3,s*(y-.4),p+.69+h/2,.29,.029,h)
                    b("yellow",x-.96,s*(y-.4),p+2,.31,.024,.31)

    def interiors(self):
        b, p = self.box,self.p
        for s in (-1,1):
            self.wall(s)
            if self.island:
                # Double column rows frame three longitudinal bays.
                for x in range(-57,58,6):
                    if self.near:
                        for j in range(16):
                            a = j*pi/8
                            u,v = cos(a),sin(a)
                            self.panel("trim",(x+.356*u,s*2.3+.356*v,p+2.36),
                                       (-v,u,0),Z,.142,4.72)
                    else:
                        b("trim",x,s*2.3,p+2.36,.68,.68,4.72)
                    b("steel",x,s*2.3,p+.21,.78,.78,.42)
                    b("ink",x,s*2.3,p+4.12,.87,.87,.22)
                    b("red",x,s*2.3,p+3.85,.74,.74,.11)
                b("shell",0,s*2.3,p+4.42,120,1.35,.47)
                b("ink",0,s*4.93,p+4.26,120,.76,.23)
                for dy in (-.235,.235):
                    b("lamp",0,s*(4.93+dy),p+4.12,119.7,.16,.07)
                b("shell",0,s*8,p+4.59,120,5.08,.25)
                b("lamp",0,s*9.81,p+4.42,119.8,.2,.062)
                b("ink",0,s*3.83,p+4.57,120,1.64,.23)
                if self.mid:
                    for i in range(-119,120):
                        b("trim",i*.5,s*3.83,p+4.4,.067,1.64,.19)
            else:
                # Low, flat soffits and a single row of tiled median piers.
                b("teal",0,s*7.98,p+3.75,120,.48,.47)
                for y in (4.83,9.68):
                    b("steel",0,s*y,p+3.81,120,.62,.33)
                    for x in range(-57,58,6):
                        b("lamp",x,s*y,p+3.61,5.79,.41,.082)
                b("red",0,s*4.3,p+3.91,120,.14,.2)
                for x in range(-57,58,6):
                    b("shell",x,s*7.98,p+1.87,.58,.53,3.74)
                    b("teal",x,s*7.98,p+.52,.63,.58,1.04)
                    b("steel",x,s*7.98,p+1.09,.66,.61,.1)
                if self.mid:
                    for x in range(-59,60,2):
                        b("pier",x,s*7.73,p+4.02,.045,6.28,.12)
        if not self.island:
            for x in range(-57,58,6):
                b("pier",x,0,self.z+2.82,.68,.64,5.64)
                b("teal",x,0,p+1.5,.73,.69,.28)
                b("shell",x,0,p+3.55,1.55,1.4,.74)
            b("steel",0,0,p+3.91,120,1.52,.32)
            for s in (-1,1):
                b("ink",0,s*.48,self.z+.88,120,.06,.08)
                b("ink",0,s*.48,self.z+1.35,120,.06,.08)
                for x in range(-59,60,2):
                    b("steel",x,s*.48,self.z+.7,.05,.06,1.4)

    def stairs(self, origin, axis, run, height, width, count):
        # Axis is horizontal and points uphill. Each landing is a real walking surface.
        x,y,z = origin
        u,v = axis
        def point(t, h, d=0):
            return (x+u*t-v*d,y+v*t+u*d,z+h)
        def step(color,t,h,w,d,thickness):
            self.box(color,*point(t,h),w if u else d,d if u else w,thickness)
        self.beam("pier",point(0,-.17),point(run,height-.17),width,.35)
        if self.near:
            for j in range(count):
                top = height*(j+1)/count
                step("tile",(j+.5)*run/count,top-.105,run/count,width-.05,.21)
                step("steel",(j+.07)*run/count,top,.043,width-.09,.012)
        if self.mid:
            for s in (-1,1):
                d = s*(width/2-.1)
                self.beam("steel",point(0,.99,d),point(run,height+.99,d),.068)
                for i in range(5):
                    self.box("steel",*point(i*run/4,height*i/4+.48,d),.057,.057,1.02)

    def hall(self):
        b = self.box
        h = -7
        # Two banks of paired stairs, with a continuous hall on both sides.
        for x,w in ((0,4),(-19.4,17.2),(19.4,17.2),(-49.4,21.2),(49.4,21.2)):
            b("tile",x,0,h-.39,w,3.2,.78)
        for s in (-1,1):
            b("tile",0,s*6.25,h-.39,120,9.3,.78)
            b("shell",0,s*7.9,h+3.78,83,15.8,.25)
            b("shell",0,s*15.55,h+1.79,50,.24,3.58)
            for x in (-35.95,35.95):
                b("shell",x,s*15.55,h+1.79,11.1,.24,3.58)
            b("shell",s*41.36,0,h+1.8,.28,31,3.6)
            b("tile",0,s*13,h-.39,83,4.2,.78)
            for k in (0,28):
                self.stairs((s*(k+14.5),0,self.p),(-s,0),5.5,3.195,3.2,18)
                b("tile",s*(k+8.25),0,self.p+3.045,1.5,3.2,.3)
                self.stairs((s*(k+7.5),0,self.p+3.195),(-s,0),5.5,3.195,3.2,18)
                if self.mid:
                    for sy in (-1,1):
                        b("steel",s*(k+6.4),sy*1.6,h+1.08,8.8,.07,.07)
                        self.panel("glass",(s*(k+6.4),sy*1.6,h+.54),X,Z,8.8,1)
                        for j in range(9):
                            b("steel",s*(k+2+j*1.1),sy*1.6,h+.54,.067,.067,1.08)
                    b("steel",s*(k+10.8),0,h+1.08,.065,3.2,.065)
                    self.panel("glass",(s*(k+10.8),0,h+.54),Y,Z,3.2,1)
                b("yellow",s*(k+16),0,self.p+.004,.27,7.32,.014)
            for x in (-28,28):
                self.gates(x,s*10.2,h)
                b("navy",x,s*8.5,h+2.97,5.7,.18,.74)
                b("red",x,s*8.5,h+2.65,5.73,.19,.09)
            for y in (4.8,12.6):
                b("lamp",0,s*y,h+3.52,82,.32,.084)
            for x in range(-39,40,6):
                b("trim",x,s*6.2,h+1.83,.58,.58,3.66)
                b("red",x,s*6.2,h+1.5,.61,.61,.17)

    def gates(self,x,y,z):
        if self.mid:
            for dx in (-2.05,-.7,.7,2.05):
                self.box("steel",x+dx,y,z+.51,.34,1.46,1.02)
                self.box("ink",x+dx,y,z+1.06,.36,1.49,.09)
                self.box("green",x+dx,y+.57,z+1.12,.21,.18,.033)

    def side_lobby(self,s):
        b, floor = self.box, self.p
        self.gates(0,s*10.25,floor)
        b("tile",0,s*12.08,floor-.13,6,1.84,.26)
        b("shell",0,s*12,floor+3.78,6,2,.26)
        for d in (-2.91,2.91):
            b("shell",d,s*12,floor+1.9,.18,2,3.8)
            self.panel("glass",(d*.86,s*10.25,floor+.59),X,Z,.54,1.11)

    def return_flight(self):
        # Repeated 5 m high module. Floor and mid-landing end flush with
        # the next flight, leaving the walkable centre of each landing clear.
        b = self.box
        b("tile",3.28,1.5,-.15,10.5,3,.3)
        b("tile",5.5,9,2.35,6,3,.3)
        self.stairs((7,3,0),(0,1),4.5,2.5,3,15)
        self.stairs((4,7.5,2.5),(0,-1),4.5,2.5,3,15)
        b("shell",8.64,5.25,2.5,.22,10.5,5)
        b("shell",2.38,6.75,2.5,.22,7.5,5)
        b("shell",5.5,10.61,2.5,6.5,.22,5)
        b("shell",5.28,-.11,2.5,6.5,.22,5)
        b("shell",.14,3.11,2.5,4.72,.22,5)
        b("shell",-2.08,1.5,2.5,.22,3,5)
        for x,y,z in ((5.5,10.48,3.86),(5.28,.02,1.36)):
            b("teal",x,y,z,6,.065,.18)
        b("lamp",5.5,10.42,4.77,4.3,.12,.12)
        b("lamp",4.5,.09,2.58,4.3,.12,.12)

    def return_exit(self):
        # A short dogleg routes the upper landing around the existing street flight.
        b = self.box
        b("tile",4,1.5,-.15,3,3,.3)
        b("tile",1.76,-1.4,-.15,7.48,2.8,.3)
        b("shell",1.76,-2.91,1.62,7.7,.22,3.6)
        b("shell",-2.09,-1.4,1.62,.22,2.8,3.6)
        b("shell",5.61,.1,1.62,.22,5.8,3.6)
        b("shell",1.76,-1.4,3.52,7.48,2.8,.2)
        b("shell",5.5,5.25,3.52,6.44,10.5,.2)
        b("shell",8.64,5.25,1.71,.22,10.5,3.42)
        b("shell",5.5,10.61,1.71,6.5,.22,3.42)
        b("shell",2.38,5.25,1.71,.22,10.5,3.42)
        b("lamp",1.76,-1.4,3.35,5,.22,.08)
        b("lamp",4,4.8,3.35,.22,8,.08)

    def entrance(self,x,s):
        island = self.island
        b = self.box
        lip = 28.5 if island else 31.1
        base = 15 if island else 13
        floor = -7 if island else self.p
        n,run,gap = (2,6,1.5) if island else (3,5.1,1.4)
        rise = (.12-floor)/n
        # Enclosed stair shaft. Top remains open within the street cutout.
        for i in range(n):
            y = base+i*(run+gap)
            bottom = floor+i*rise
            self.stairs((x,s*y,bottom),(0,s),run,rise,3.94,20 if island else 17)
            if i < n-1:
                b("tile",x,s*(y+run+gap/2),bottom+rise-.16,3.94,gap,.32)
                self.beam("shell",(x,s*y,bottom+3.32),(x,s*(y+run),bottom+rise+3.32),4.18,.24)
                b("shell",x,s*(y+run+gap/2),bottom+rise+3.32,4.18,gap,.24)
            for dx in (-2.08,2.08):
                self.beam("teal" if not island else "red",
                          (x+dx*.95,s*y,bottom+1.49),(x+dx*.95,s*(y+run),bottom+rise+1.49),.09,.14)
            if self.mid and i < n-1:
                self.beam("lamp",(x,s*y,bottom+3.13),(x,s*(y+run),bottom+rise+3.13),.23,.063)
        for dx in (-2.1,2.1):
            b("shell",x+dx,s*(base+lip)/2,floor/2-.3,.28,lip-base,-floor+.42)
            b("shell",x+dx,s*(lip-4),.05,.28,8,.4)
        # Only this compact entrance pavilion rises above street level.
        center = s*(lip-2.9)
        b("tile",x,s*(lip+1.25),-.04,5.3,2.5,.32)
        b("yellow",x,s*(lip+1.94),.127,3.95,.3,.016)
        b("shell",x,s*(lip-8.04),1.57,4.94,.32,3.58)
        for dx in (-2.33,2.33):
            b("pier",x+dx,center,.43,.53,10.6,1)
            b("steel",x+dx,center,.96,.58,10.62,.1)
            self.panel("glass",(x+dx,center,2.04),Y,Z,10.35,2.14)
            for j in range(6):
                b("trim" if island else "blue",x+dx,s*(lip-8+j*2.07),2.04,.19,.14,2.28)
            b("steel",x+dx,center,2.58,.13,10.45,.08)
            b("navy" if island else "blue",x+dx,center,3.19,.55,10.68,.31)
        if island:
            for j in range(10):
                a,c = -2.6+j*.52,-2.6+(j+1)*.52
                def arch(t):
                    return 4.24-.136*t*t
                self.beam("teal",(x+a,center,arch(a)),(x+c,center,arch(c)),10.9,.1)
                for k in range(6):
                    y = center+(k-2.5)*2.18
                    self.beam("trim",(x+a,y,arch(a)),(x+c,y,arch(c)),.14,.18)
        else:
            b("shell",x,center,3.49,5.53,11,.43)
            for d in (-2.71,2.71):
                b("blue",x+d,center,3.44,.18,11.02,.38)
            if self.mid:
                for j in range(-4,5):
                    b("trim",x+.59*j,center,3.75,.079,10.98,.09)
        b("navy" if island else "blue",x,s*(lip+2.59),3.27,5.65,.34,1.05)
        b("red",x,s*(lip+2.77),2.84,5.67,.045,.17)
        b("lamp",x,s*(lip+1.66),3.08,3.82,.22,.078)


def save_parts(station, name, lod):
    for part, mesh in station.parts.items():
        if mesh.indices:
            mesh.save(f"{name}_{part}_lod{lod}",MESH)


if __name__ == "__main__":
    MESH.mkdir(parents=True,exist_ok=True)
    for lod in range(3):
        steps = Subway(lod,False)
        steps.return_flight()
        save_parts(steps,"return",lod)
        exit_landing = Subway(lod,False)
        exit_landing.return_exit()
        save_parts(exit_landing,"return_top",lod)
    for name in ("guomao","bajiao"):
        for lod in range(3):
            station = Subway(lod,name=="guomao")
            station.platform()
            station.interiors()
            if station.island:
                station.hall()
            else:
                for side in (-1,1):
                    station.side_lobby(side)
            save_parts(station,name,lod)
            entry = Subway(lod,station.island)
            for side in (-1,1):
                for x in ((-28,28) if station.island else (0,)):
                    entry.entrance(x,side)
            save_parts(entry,name+"_entry",lod)
