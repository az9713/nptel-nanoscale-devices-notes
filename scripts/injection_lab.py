"""Independent Cartesian phase-space moments and fixed-charge injection."""
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import expit
from scipy.constants import k,e,m_e,hbar,h
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
def Fhalf(z):
    return 4/np.sqrt(np.pi)*quad(lambda t:t*t*expit(z-t*t),0,np.sqrt(max(z,0)+55),epsabs=1e-12)[0]
def Fminus(z):
    return 2/np.sqrt(np.pi)*quad(lambda t:expit(z-t*t),0,np.sqrt(max(z,0)+55),epsabs=1e-12)[0]
def Fzero(z):return np.logaddexp(0,z)
mass=.2*m_e;temp=300.;thermal=k*temp/e;v0=np.sqrt(2*k*temp/(np.pi*mass))
nodes,weights=leggauss(180)
checks=[]
for eta in [-4.,0.,4.]:
    R=np.sqrt(max(eta,0)+50)
    xp=(nodes+1)*R/2;wp=weights*R/2
    yy=nodes*R;wy=weights*R
    energy=xp[:,None]**2+yy[None,:]**2
    measure=wp[:,None]*wy[None,:]
    for u in [0.,.5,5.]:
        fs=expit(eta-energy);fd=expit(eta-u-energy)
        # Density sums both velocity half-planes; current subtracts their moments.
        den=np.sum((fs+fd)*measure)
        numerator=np.sum(xp[:,None]*(fs-fd)*measure)
        cartesian=np.sqrt(2*k*temp/mass)*numerator/den
        analytic=v0*(Fhalf(eta)-Fhalf(eta-u))/(Fzero(eta)+Fzero(eta-u))
        assert abs(cartesian-analytic)/v0<1e-8
        checks.append(dict(eta_source=eta,qV_over_kT=u,cartesian_velocity_m_s=float(cartesian),fermi_integral_velocity_m_s=analytic))
fixed=[]
for eta0 in [-5.,0.,4.]:
    equilibrium=Fzero(eta0)
    eta=brentq(lambda z:(Fzero(z)+Fzero(z-30))/2-equilibrium,eta0,eta0+10)
    fixed.append(dict(equilibrium_eta=eta0,high_bias_eta=eta,barrier_shift_meV=-1000*thermal*(eta-eta0)))
assert abs(fixed[0]['barrier_shift_meV']+1000*thermal*np.log(2))<.1
wire=[]
for eta in [-3.,0.,4.]:
    u=2.
    I=2*e*k*temp/h*(Fzero(eta)-Fzero(eta-u))
    n1=np.sqrt(2*mass*k*temp)/(2*np.sqrt(np.pi)*hbar)*(Fminus(eta)+Fminus(eta-u))
    vv=v0*(Fzero(eta)-Fzero(eta-u))/(Fminus(eta)+Fminus(eta-u))
    assert abs(I/(e*n1)-vv)/v0<1e-12
    wire.append(dict(eta_source=eta,qV_over_kT=u,current_A=I,linear_density_m_inverse=n1,velocity_m_s=vv))
report=dict(passed=True,cartesian_moment_checks=checks,fixed_charge_compensation=fixed,nanowire_checks=wire,thermal_speed_m_s=v0)
(ROOT/'injection-checks.json').write_text(json.dumps(report,indent=2)+'\n')
plt.rcParams.update({'figure.facecolor':'#101722','axes.facecolor':'#101722','text.color':'#e4eaf1','axes.labelcolor':'#e4eaf1','xtick.color':'#bac8d8','ytick.color':'#bac8d8','axes.edgecolor':'#71849b','font.size':11,'svg.fonttype':'none'})
fig,ax=plt.subplots(1,2,figsize=(11,4.3),layout='constrained')
z=np.linspace(-4,4,600);normal=np.exp(-z*z/2)/np.sqrt(2*np.pi)
for u,col in [(0,'#84b6ff'),(1,'#ffbf70'),(5,'#65dbc5')]:
    a=np.exp(-u);density=2/(1+a)*normal*np.where(z>=0,1,a)
    ax[0].plot(z,density,color=col,label=f'qV/kT = {u}')
ax[0].set(xlabel='Longitudinal velocity / thermal rms speed',ylabel='Normalized probability density',title='Fixed total charge; nondegenerate distribution')
us=np.linspace(0,12,100)
for eta,col in [(-4,'#65dbc5'),(0,'#84b6ff'),(4,'#ffbf70')]:
    vv=[(Fhalf(eta)-Fhalf(eta-u))/(Fzero(eta)+Fzero(eta-u)) for u in us]
    ax[1].plot(us,vv,color=col,label=f'Fixed source eta = {eta}')
ax[1].set(xlabel='Drain bias qV / kT',ylabel='Net barrier velocity / nondegenerate speed',title='Degenerate source injection exceeds thermal value')
for a in ax:a.grid(alpha=.17);a.legend(facecolor='#101722',labelcolor='#e4eaf1',fontsize=8)
fig.savefig(ROOT/'assets/ballistic-injection.svg');plt.close(fig)
print(json.dumps(report,indent=2))
