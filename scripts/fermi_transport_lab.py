"""Check normalized Fermi integrals, fixed-density conductance and averaging."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import expit
from scipy.constants import hbar,h,k,e,m_e
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
def fmhalf(eta):
    return 2/np.sqrt(np.pi)*quad(lambda t:expit(eta-t*t),0,np.sqrt(max(eta,0)+60),epsabs=1e-12)[0]
def fhalf(eta):
    return 4/np.sqrt(np.pi)*quad(lambda t:t*t*expit(eta-t*t),0,np.sqrt(max(eta,0)+60),epsabs=1e-12)[0]
checks=[]
for eta in [-8,-3,0,3,10]:
    direct=quad(lambda x:np.sqrt(x)*expit(eta-x)*expit(x-eta),0,max(eta,0)+60,epsabs=1e-12)[0]
    special=np.sqrt(np.pi)/2*fmhalf(eta)
    derivative=(fhalf(eta+1e-4)-fhalf(eta-1e-4))/2e-4
    assert abs(direct-special)/special<1e-8
    assert abs(derivative-fmhalf(eta))/fmhalf(eta)<1e-8
    checks.append(dict(eta=eta,direct_mode_average=direct,special_function=special,derivative=derivative))
mass=.2*m_e; width=1e-6; density=1e16;temp=300
Nc=mass*k*temp/(np.pi*hbar*hbar)
eta=float(np.log(np.expm1(density/Nc)))
G0=2*e*e/h
G=G0*width*np.sqrt(2*mass*k*temp)/(np.pi*hbar)*np.sqrt(np.pi)/2*fmhalf(eta)
Gzero=G0*width*np.sqrt(2*np.pi*density)/np.pi
lam=np.array([1.,9.]);L=3.
actual=float(np.mean(L*lam/(L+lam)))
harmonic=float(L*np.mean(lam)/(L+np.mean(lam)))
assert abs(actual-1.5)<1e-12 and abs(harmonic-1.875)<1e-12
report=dict(passed=True,fermi_integral_checks=checks,
            fixed_density_example=dict(mass_me=.2,width_m=width,density_m2=density,temperature_K=temp,eta=eta,conductance_S=G,zero_temperature_conductance_S=Gzero),
            mobility_counterexample=dict(equal_weight_lambda=[1,9],L=L,actual=actual,harmonic_of_averages=harmonic,overestimate_fraction=harmonic/actual-1))
(ROOT/'fermi-transport-checks.json').write_text(json.dumps(report,indent=2)+'\n')
plt.rcParams.update({'figure.facecolor':'#101722','axes.facecolor':'#101722','text.color':'#e4eaf1','axes.labelcolor':'#e4eaf1','xtick.color':'#bac8d8','ytick.color':'#bac8d8','axes.edgecolor':'#71849b','font.size':11,'svg.fonttype':'none'})
fig,ax=plt.subplots(1,2,figsize=(11,4.2),layout='constrained')
etas=np.linspace(-7,10,160)
ax[0].semilogy(etas,[fmhalf(z) for z in etas],color='#65dbc5',label='normalized F(-1/2)')
ax[0].semilogy(etas,np.exp(etas),color='#ffbf70',linestyle='--',label='Boltzmann exp(eta)')
ax[0].set(xlabel='Reduced chemical potential eta',ylabel='Fermi integral',ylim=(.0005,20))
ax[0].legend(facecolor='#101722',labelcolor='#e4eaf1',fontsize=9)
temps=np.linspace(5,600,120)
ratios=[]
for t in temps:
    nc=mass*k*t/(np.pi*hbar*hbar);z=np.log(np.expm1(density/nc))
    gg=G0*width*np.sqrt(2*mass*k*t)/(np.pi*hbar)*np.sqrt(np.pi)/2*fmhalf(z)
    ratios.append(gg/Gzero)
ax[1].plot(temps,ratios,color='#84b6ff')
ax[1].set(xlabel='Temperature (K)',ylabel='G / zero-temperature G',ylim=(.4,1.04))
ax[1].text(45,.48,'Fixed sheet density 10^16 / m²\nOne valley; mass 0.2 electron masses',color='#e4eaf1')
for a in ax:a.grid(alpha=.17)
fig.savefig(ROOT/'assets/fermi-transport.svg');plt.close(fig)
print(json.dumps(report,indent=2))
