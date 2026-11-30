"""Independent finite-bias check of linear thermoelectric moments, SI units."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.constants import elementary_charge as q, Boltzmann as kb, h
from scipy.special import expit
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
T = 300.
kt = kb*T
# x = (E-mu)/(kT), one orbital mode, spin is in 2/h.
def kernel(x):
    return expit(2*(x-1.5))
def weight(x):
    return expit(x)*expit(-x)
m = np.array([quad(lambda x: kernel(x)*x**j*weight(x), -40, 40,
                   epsabs=1e-11)[0] for j in range(3)])
A = 2/h*m*np.array([1,kt,kt**2])
G = q*q*A[0]
S = -A[1]/(q*T*A[0])
kappa = (A[2]-A[1]**2/A[0])/T
Pi = -A[1]/(q*A[0])
assert abs(Pi-T*S) < 1e-15 and kappa > 0
checks=[]
for scale in [1e-2,5e-3]:
    dT=scale*T
    dmu=.3*scale*kt
    TL,TR=T+dT/2,T-dT/2
    def forcing(x):
        E=x*kt
        return expit((dmu/2-E)/(kb*TL))-expit((-dmu/2-E)/(kb*TR))
    direct=np.array([2/h*kt**(j+1)*quad(
        lambda x: kernel(x)*x**j*forcing(x),-40,40,epsabs=1e-12)[0]
        for j in range(2)])
    linear=np.array([A[0]*dmu+A[1]*dT/T,A[1]*dmu+A[2]*dT/T])
    checks.append(dict(relative_step=scale,max_relative_error=float(max(abs(direct/linear-1)))))
assert checks[1]['max_relative_error'] < checks[0]['max_relative_error']/3.8
# At I_c=0 heat conductance is a variance, not the raw second moment.
variance=m[2]/m[0]-(m[1]/m[0])**2
assert np.isclose(kappa,2*kb**2*T/h*m[0]*variance)
widths=np.geomspace(.03,5,80)
rows=[]
for width in widths:
    z=np.array([quad(lambda x: x**j*weight(x),2-width/2,2+width/2,
                     epsabs=1e-12)[0] for j in range(3)])
    gg=2*q*q/h*z[0]
    ss=-kb/q*z[1]/z[0]
    kk=2*kb**2*T/h*(z[2]-z[1]**2/z[0])
    rows.append([width,gg,ss,kk,gg*ss**2])
rows=np.array(rows)
assert rows[0,1]<rows[-1,1] and rows[0,4]<rows[-1,4]
plt.style.use('dark_background')
fig,ax=plt.subplots(1,2,figsize=(10,4),layout='constrained')
x=np.linspace(-7,9,400)
ax[0].plot(x,kernel(x),label='Orbital transmission')
ax[0].plot(x,weight(x),label='Fermi window, dimensionless')
ax[0].set(xlabel='Energy relative to mu / kT',ylabel='Dimensionless weight',title='Asymmetry selects mean transported energy')
ax[0].legend(fontsize=8)
ax[1].loglog(rows[:,0],rows[:,1]/(2*q*q/h),label='G / conductance quantum')
ax[1].loglog(rows[:,0],rows[:,4]/(2*kb**2/h),label='Power factor / (2 kB squared / h)')
ax[1].set(xlabel='Pass-window width / kT',ylabel='Normalized value',title='Unit-height filter centered at 2 kT')
ax[1].legend(fontsize=8)
fig.savefig(ROOT/'assets/thermoelectric-moments.svg')
plt.close(fig)
report=dict(passed=True,temperature_K=T,moments_dimensionless=m.tolist(),
            conductance_S=G,seebeck_V_K=S,peltier_V=Pi,
            open_circuit_heat_conductance_W_K=kappa,
            raw_heat_coefficient_W_K=A[2]/T,
            finite_bias_checks=checks,variance_dimensionless=variance,
            sharp_window=dict(width_kT=rows[0,0],conductance_S=rows[0,1],
                              power_factor_W_K2=rows[0,4]),
            conventions='Physical charge current left to right Ic=-q JN; deltaT=TL-TR; deltaV=VL-VR=-(muL-muR)/q; S=-deltaV/deltaT at Ic=0; heat positive left to right.',
            limits='Elastic single orbital transmission, linear response, no phonon heat. Fixed-height narrowing has vanishing conductance and power.')
(ROOT/'thermoelectric-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
