import numpy as np
from scipy.integrate import solve_ivp
G=4*np.pi**2; AU=1.495978707e8
def run(a,mp,phase,T=50,ev=0.00677,av=0.72333):
    n=len(phase)
    def venus(t):
        M=2*np.pi*t/av**1.5; E=M+ev*np.sin(M)
        return av*(np.cos(E)-ev), av*np.sqrt(1-ev**2)*np.sin(E)
    def f(t,y):
        x,yy,u,v=y.reshape(4,n); r3=(x*x+yy*yy)**1.5; vx,vy=venus(t); dx,dy=vx-x,vy-yy; d3=(dx*dx+dy*dy)**1.5; rv3=(vx*vx+vy*vy)**1.5
        return np.concatenate([u,v,-G*x/r3+G*mp*(dx/d3-vx/rv3),-G*yy/r3+G*mp*(dy/d3-vy/rv3)])
    vc=2*np.pi/np.sqrt(a)
    y0=np.concatenate([a*np.cos(phase),a*np.sin(phase),-vc*np.sin(phase),vc*np.cos(phase)])
    t=np.linspace(0,T,2001); s=solve_ivp(f,(0,T),y0,t_eval=t,rtol=1e-9,atol=1e-11,method='DOP853').y.reshape(4,n,-1)
    r=np.hypot(s[0],s[1])
    tt=t; vx,vy=venus(tt); dmin=np.hypot(s[0]-vx,s[1]-vy).min()
    return (np.ptp(r,axis=1)*AU/2/1e6), dmin*AU/1e6
ph=np.linspace(0,2*np.pi,24,endpoint=False)
for a in (.65,.68,.70):
    w,d=run(a,2.4478e-6,ph); print(a,'radial half-swing Mkm P10/50/90',np.percentile(w,[10,50,90]).round(2),'closest to Venus Mkm',round(d,2))
print('synodic yr',1/(1/.7**1.5-1/.72333**1.5),'chaotic half width AU',1.3*2.4478e-6**(2/7)*.72333)
g=G*2.4478e-6/(0.0183)**2*1.496e11/(3.156e7)**2; print('Venus pull at perihelion gap, um/s2',g*1e6,'-> N on 31 t',g*31e3)
