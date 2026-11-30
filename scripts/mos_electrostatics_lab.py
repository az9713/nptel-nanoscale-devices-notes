"""Poisson first integral, independent boundary solve and gate capacitance."""
import json
from pathlib import Path
import numpy as np
from scipy.constants import epsilon_0,k,e
from scipy.integrate import solve_bvp
from scipy.optimize import brentq
from scipy.sparse import diags,kron,eye
from scipy.sparse.linalg import spsolve
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
T=300.;vt=k*T/e;eps=11.7*epsilon_0;NA=1e23;ni=1e16
p=(NA+np.sqrt(NA**2+4*ni**2))/2;n=ni**2/p
Ld=np.sqrt(eps*k*T/(e*e*(p+n)));cox=3.9*epsilon_0/2e-9
def F(u):return p*(np.expm1(-u)+u)+n*(np.expm1(u)-u)
def Q(psi):
    if abs(psi)<1e-14:return 0.
    return -np.sign(psi)*np.sqrt(2*eps*k*T*max(F(psi/vt),0))
u_s=5.;z=np.linspace(0,16,400)
def ode(z,Y):return np.vstack((Y[1],(p*(1-np.exp(-Y[0]))+n*np.expm1(Y[0]))/(p+n)))
solution=solve_bvp(ode,lambda a,b:np.array([a[0]-u_s,b[0]]),z,np.vstack((u_s*np.exp(-z),-u_s*np.exp(-z))),tol=1e-8,max_nodes=4000)
assert solution.success
q_bvp=eps*vt/Ld*solution.y[1,0]
relative=abs(q_bvp/Q(u_s*vt)-1)
assert relative<1e-7
phiB=vt*np.log(p/ni);threshold=2*phiB+np.sqrt(4*e*NA*eps*phiB)/cox
vg=np.linspace(-.5,1.8,450)
psis=np.array([brentq(lambda psi:psi-Q(psi)/cox-v,-1.,1.5) for v in vg])
delta=1e-5
Cs=np.array([-(Q(psi+delta)-Q(psi-delta))/(2*delta) for psi in psis]);Cg=cox*Cs/(cox+Cs)
gate=-np.array([Q(psi) for psi in psis]);numeric=np.gradient(gate,vg)
assert np.max(abs((numeric[5:-5]-Cg[5:-5])/cox))<.001
# Discrete 2D Laplace perturbation: source, top/bottom fixed at zero;
# drain carries sin(pi*y/t). Compare with exact strip mode.
nx=99;ny=39;length=3.;thick=1.;dx=length/(nx+1);dy=thick/(ny+1)
Tx=diags([np.ones(nx-1),-2*np.ones(nx),np.ones(nx-1)],[-1,0,1])/dx**2
Ty=diags([np.ones(ny-1),-2*np.ones(ny),np.ones(ny-1)],[-1,0,1])/dy**2
operator=kron(eye(ny),Tx)+kron(Ty,eye(nx))
y=np.arange(1,ny+1)*dy;x=np.arange(1,nx+1)*dx
rhs=np.zeros((ny,nx));rhs[:,-1]=-np.sin(np.pi*y/thick)/dx**2
field=spsolve(operator.tocsr(),rhs.ravel()).reshape(ny,nx)
exact=np.sin(np.pi*y[:,None]/thick)*np.sinh(np.pi*x[None,:]/thick)/np.sinh(np.pi*length/thick)
assert np.max(abs(field-exact))<.001
report=dict(passed=True,parameters=dict(NA_m3=NA,ni_m3=ni,T_K=T,oxide_nm=2),debye_length_nm=Ld*1e9,bulk_p_m3=p,bulk_n_m3=n,first_integral_charge_C_m2=Q(u_s*vt),independent_BVP_charge_C_m2=q_bvp,relative_error=relative,threshold_approx_V=threshold,phiB_V=phiB,capacitance_max_normalized_error=float(np.max(abs((numeric[5:-5]-Cg[5:-5])/cox))),laplace_strip_max_error=float(np.max(abs(field-exact))))
(ROOT/'mos-electrostatics-checks.json').write_text(json.dumps(report,indent=2)+'\n')
plt.rcParams.update({'figure.facecolor':'#101722','axes.facecolor':'#101722','text.color':'#e4eaf1','axes.labelcolor':'#e4eaf1','xtick.color':'#bac8d8','ytick.color':'#bac8d8','axes.edgecolor':'#71849b','font.size':11,'svg.fonttype':'none'})
fig,ax=plt.subplots(1,2,figsize=(11,4.3),layout='constrained')
ax[0].plot(vg,psis,color='#65dbc5',label='surface potential');ax[0].axhline(2*phiB,color='#ffbf70',linestyle='--',label='2 phiB criterion')
ax[0].set(xlabel='Gate voltage minus flat-band voltage (V)',ylabel='Surface potential (V)')
ax[1].plot(vg,Cg/cox,color='#84b6ff',label='quasistatic gate / oxide capacitance');ax[1].set(xlabel='Gate voltage minus flat-band voltage (V)',ylabel='Normalized capacitance',ylim=(0,1.05))
for a in ax:a.grid(alpha=.17);a.legend(facecolor='#101722',labelcolor='#e4eaf1',fontsize=8)
fig.savefig(ROOT/'assets/mos-electrostatics.svg');plt.close(fig)
print(json.dumps(report,indent=2))
