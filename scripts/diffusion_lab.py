"""Independent persistent-random-walk, finite-volume, and response checks."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import expit
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
rng=np.random.default_rng(117107149)
receipts=[]
for length in [.1,1.,10.]:
    # Each positive incident trajectory begins at the left surface. Reversals
    # have exponential path lengths of mean 1; both ends absorb exits.
    n=70000
    x=np.zeros(n); direction=np.ones(n); alive=np.ones(n,dtype=bool)
    transmitted=np.zeros(n,dtype=bool)
    while alive.any():
        ids=np.flatnonzero(alive)
        x[ids]+=direction[ids]*rng.exponential(size=len(ids))
        right=x[ids]>=length; left=x[ids]<=0
        transmitted[ids[right]]=True
        alive[ids[right|left]]=False
        direction[ids[~(right|left)]]*=-1
    observed=float(transmitted.mean()); expected=1/(1+length)
    se=float(np.sqrt(expected*(1-expected)/n))
    assert abs(observed-expected)<6*se
    receipts.append(dict(L_over_lambda=length,trajectories=n,
                         measured=observed,expected=expected,standard_error=se))

# Independently solve a fixed-boundary second-difference equation, rather
# than inserting a linear analytic profile into the charge/flux formula.
n=199; dx=1/(n+1)
matrix=np.diag(np.full(n,2.))+np.diag(np.full(n-1,-1.),1)+np.diag(np.full(n-1,-1.),-1)
rhs=np.zeros(n);rhs[0]=1
profile=np.r_[1,np.linalg.solve(matrix,rhs),0]
flux=-np.diff(profile)/dx
inventory=np.trapezoid(profile,dx=dx)
assert np.max(abs(flux-1))<1e-10 and abs(inventory-.5)<1e-12

# Dimensionless energies x=(E-Ec)/kT. M=sqrt(x), lambda/L=(1+x)/3.
# Compare differentiation of a finite-bias integral with thermal convolution.
eta=1.3
def throughput(x):
    return np.sqrt(x)*(1+x)/(4+x)
kernel=lambda x:expit(eta-x)*expit(x-eta)
linear=quad(lambda x:throughput(x)*kernel(x),0,80,epsabs=1e-11)[0]
finite=[]
for bias in [.2,.1,.05]:
    val=quad(lambda x:throughput(x)*(expit(eta+bias/2-x)-expit(eta-bias/2-x)),0,80,epsabs=1e-11)[0]/bias
    finite.append(dict(qV_over_kT=bias,normalized_conductance=val,error=abs(val-linear)))
assert finite[-1]['error']<finite[0]['error']/14
report=dict(passed=True,random_walk=receipts,
            finite_volume=dict(nodes=n+2,max_flux_error=float(np.max(abs(flux-1))),inventory=float(inventory)),
            thermal_response=dict(convolution=linear,finite_bias=finite))
(ROOT/'diffusion-checks.json').write_text(json.dumps(report,indent=2)+'\n')

plt.rcParams.update({'figure.facecolor':'#101722','axes.facecolor':'#101722','text.color':'#e4eaf1','axes.labelcolor':'#e4eaf1','xtick.color':'#bac8d8','ytick.color':'#bac8d8','axes.edgecolor':'#71849b','font.size':11,'svg.fonttype':'none'})
fig,ax=plt.subplots(1,2,figsize=(11,4.2),layout='constrained')
z=np.geomspace(.03,30,250)
ax[0].plot(z,1/(1+z),color='#65dbc5',label='two-stream solution')
ax[0].errorbar([r['L_over_lambda'] for r in receipts],[r['measured'] for r in receipts],yerr=[3*r['standard_error'] for r in receipts],fmt='o',color='#ffbf70',label='random walks; 3 SE')
ax[0].set(xscale='log',xlabel='L / backscattering mean free path',ylabel='Transmission probability',ylim=(0,1.04))
ax[0].legend(facecolor='#101722',labelcolor='#e4eaf1',fontsize=9)
xx=np.linspace(0,1,len(profile));ax[1].plot(xx,profile,color='#84b6ff',label='finite-volume excess density')
ax[1].fill_between(xx,profile,alpha=.2,color='#84b6ff')
ax[1].text(.22,.18,'Stored excess = 1/2\nBoundary-driven steady state',color='#e4eaf1')
ax[1].set(xlabel='Position x / L',ylabel='Excess density / source excess',ylim=(0,1.05))
for a in ax:a.grid(alpha=.17)
fig.savefig(ROOT/'assets/diffusion-response.svg');plt.close(fig)
print(json.dumps(report,indent=2))
