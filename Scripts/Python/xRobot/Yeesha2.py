from Plasma import *
import xRobot.CloneObjects as c

def glow(bOn=True, n=0, x=0, y=0, z=0, roty=0):
    myPos = PtGetLocalAvatar().getLocalToWorld()
    c.PutYeeshaGlowHere(show=bOn, load=bOn, nb=10, num=n, scale=3, pos=myPos, attach=False, dx=x, dy=y, dz=z, rx=0, ry=roty, rz=0, cr=1, cg=1, cb=1, ca=1)

"""
Example of usage :
import xRobot.Yeesha2 as y
y.glow(True,1,0,0,6,90)
y.glow(True,2,0,-5,6,90)
y.glow(True,3,0,5,6,90)
y.glow(True,4,0,0,6,90)
y.glow(True,5,0,0,6,90)
"""
