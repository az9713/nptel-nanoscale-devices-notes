"""Top-of-barrier current, load-line, charge/flux and swing checks."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import expit
from scipy.optimize import brentq
from scipy.constants import e,k,h,hbar,m_e
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
temp=300.;kt=k*temp;kte=kt/e;mass=.2*m_e;W=1e-6
C=W*np.sqrt(2*mass)/(np.pi*hbar)
def half(z):
    return 4/np.sqrt(np.pi)*quad(lambda u:u*u*expit(z-u*u),0,np.sqrt(max(z,0)+60),epsabs=1e-11)[0]
def current(vg,vd,ad=0.):
    eb=.30-.55*vg-ad*vd
    return 2*e/h*C*kt**1.5*np.sqrt(np.pi)/2*(half(-eb/kte)-half((-vd-eb)/kte))
VDD=.8;R=15000.;VG=.45
vd=brentq(lambda v:current(VG,v)-(VDD-v)/R,0,VDD)
delta=1e-5
gm=(current(VG+delta,vd)-current(VG-delta,vd))/(2*delta)
gd=(current(VG,vd+delta)-current(VG,vd-delta))/(2*delta)
gain=-gm/(1/R+gd)
outputs=[brentq(lambda v:current(vg,v)-(VDD-v)/R,0,VDD) for vg in [VG-delta,VG+delta]]
finitegain=(outputs[1]-outputs[0])/(2*delta)
assert abs(finitegain/gain-1)<1e-6
eb=.30-.55*VG;eta=-eb/kte
# An independent integral over continuous transverse k_y channels. Each
# longitudinal 1D branch contributes an exactly integrated logarithm.
transverse=2*e/h*W/(2*np.pi)*np.sqrt(2*mass*kt)/hbar*kt*quad(lambda u:np.logaddexp(0,eta-u*u)-np.logaddexp(0,eta-vd/kte-u*u),-12,12,epsabs=1e-11)[0]
assert abs(transverse/current(VG,vd)-1)<1e-9
# Nondegenerate top-of-barrier charge/flux identity, keeping barrier fixed.
v_inj=np.sqrt(2*kt/(np.pi*mass));nplus=1e15
chargechecks=[]
for v in [0,.001,.025,.1,.3]:
    ratio=np.exp(-v/kte);nminus=nplus*ratio
    exact=e*W*v_inj*(nplus-nminus)
    eliminated=e*W*(nplus+nminus)*v_inj*np.tanh(v/(2*kte))
    assert abs(exact-eliminated)<1e-18
    chargechecks.append(dict(vd=v,direct_A=exact,charge_eliminated_A=eliminated))
alpha=.75;ad=.06
vgs=np.linspace(.05,.2,100);vds=.5
logs=(alpha*vgs+ad*vds-.30)/(kte*np.log(10))
slope=np.polyfit(vgs,logs,1)[0];swing=1/slope
assert abs(swing/(np.log(10)*kte/alpha)-1)<1e-10
report=dict(passed=True,parameters=dict(T_K=temp,mass_me=.2,width_m=W,barrier_eV='.30-.55*Vg (no charge feedback)',VDD=VDD,load_ohm=R),load_point=dict(VG=VG,VD=vd,I_A=current(VG,vd),gm_S=gm,gds_S=gd,analytic_gain=gain,finite_difference_gain=finitegain,transverse_integral_A=transverse),charge_flux_checks=chargechecks,subthreshold=dict(alpha_g=alpha,alpha_d=ad,swing_V_per_decade=swing,DIBL_V_per_V=ad/alpha))
(ROOT/'mosfet-checks.json').write_text(json.dumps(report,indent=2)+'\n')
plt.rcParams.update({'figure.facecolor':'#101722','axes.facecolor':'#101722','text.color':'#e4eaf1','axes.labelcolor':'#e4eaf1','xtick.color':'#bac8d8','ytick.color':'#bac8d8','axes.edgecolor':'#71849b','font.size':11,'svg.fonttype':'none'})
fig,ax=plt.subplots(1,2,figsize=(11,4.2),layout='constrained')
x=np.linspace(0,1,300)
for vg,col in [(0,'#ffbf70'),(.3,'#84b6ff'),(.6,'#65dbc5')]:
    ax[0].plot(x,-.15+(.45-.55*vg)*np.sin(np.pi*x)**2,color=col,label=f'Gate {vg:.1f} V')
ax[0].axhline(0,color='#bac8d8',linestyle='--',label='common source/drain chemical potential')
ax[0].set(xlabel='Source → channel → drain (normalized x)',ylabel='Conduction edge (eV)',title='Gate lowers the channel barrier; Vd = 0')
ax[0].legend(facecolor='#101722',labelcolor='#e4eaf1',fontsize=8)
vs=np.linspace(0,VDD,130)
for vg,col in [(.4,'#ffbf70'),(.45,'#84b6ff'),(.5,'#65dbc5')]:
    ax[1].plot(vs,[current(vg,v)*1e6 for v in vs],color=col,label=f'Gate {vg:.2f} V')
ax[1].plot(vs,(VDD-vs)/R*1e6,color='#c49dff',linestyle='--',label='load line')
ax[1].plot(vd,current(VG,vd)*1e6,'o',color='white')
ax[1].set(xlabel='Drain voltage (V)',ylabel='Drain current (μA)',title='Intersection satisfies device and circuit')
ax[1].legend(facecolor='#101722',labelcolor='#e4eaf1',fontsize=8)
for a in ax:a.grid(alpha=.17)
fig.savefig(ROOT/'assets/mosfet-barrier-load.svg');plt.close(fig)

fig,ax=plt.subplots(1,2,figsize=(11,4.2),layout='constrained')
vs=np.linspace(0,.25,300)
ax[0].plot(vs,np.tanh(vs/(2*kte)),color='#65dbc5',label='Fixed total barrier charge: tanh(qV/2kT)')
ax[0].plot(vs,1-np.exp(-vs/kte),color='#ffbf70',linestyle='--',label='Fixed injected source density: 1-exp(-qV/kT)')
ax[0].set(xlabel='Drain voltage (V)',ylabel='Current / its large-bias limit',title='Two different charge boundary conditions')
ax[0].legend(facecolor='#101722',labelcolor='#e4eaf1',fontsize=8)
vg=np.linspace(0,.35,200)
for vd_,col in [(.05,'#84b6ff'),(.5,'#ffbf70')]:
    log=(alpha*vg+ad*vd_-.30)/(kte*np.log(10))+np.log10(1-np.exp(-vd_/kte))
    ax[1].plot(vg,log,color=col,label=f'Drain {vd_} V')
ax[1].set(xlabel='Gate voltage (V)',ylabel='log10(current / prefactor)',title='Subthreshold slope and drain coupling')
ax[1].legend(facecolor='#101722',labelcolor='#e4eaf1',fontsize=9)
for a in ax:a.grid(alpha=.17)
fig.savefig(ROOT/'assets/mosfet-regimes.svg');plt.close(fig)
print(json.dumps(report,indent=2))
