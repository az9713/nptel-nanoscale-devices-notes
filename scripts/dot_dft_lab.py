"""Charge self-consistency and a separate exact two-site density example."""
import json
from pathlib import Path
import numpy as np
from scipy.constants import elementary_charge as q, hbar, Boltzmann as kb
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import expit
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
T=300.; ktev=kb*T/q
eps0=.08; coupling=.002; alpha=.2; eta=.5
# Energies in eV throughout population quadrature. DOS includes two spin states.
def dos(E,eps):
    return 2/np.pi*(coupling/2)/((E-eps)**2+(coupling/2)**2)
def pop_quad(mu,eps):
    return quad(lambda E: dos(E,eps)*expit((mu-E)/ktev),-20,20,
                points=[eps],epsabs=1e-10,limit=300)[0]
nodes,weights=np.polynomial.legendre.leggauss(700)
theta=nodes*np.pi/2
def pop(mu,eps):
    # E=eps+(Gamma/2)tan(theta) cancels the Lorentzian. Infinite
    # tails are included and repeated ODE evaluations become vector operations.
    return float(np.dot(weights,expit((mu-eps-coupling/2*np.tan(theta))/ktev)))
quadrature_errors=[]
for mu,eps in [(0,.08),(-.3,-.1),(.1,.02)]:
    quadrature_errors.append(abs(pop(mu,eps)-pop_quad(mu,eps)))
# Finite [-20,20] reference omits a small Lorentzian tail; allow that
# explicitly rather than call a truncated integral exact.
assert max(quadrature_errors)<4e-5
N0=pop(0,eps0)
rateS=1.3e12; rateD=.7e12
def solve(V):
    muS=0.; muD=-V
    # Capacitive Laplace shift plus repulsive charging; state filling is
    # already represented by the DOS integral and is not added a second time.
    def occupation(N):
        eps=eps0-eta*V+alpha*(N-N0)
        ns,nd=pop(muS,eps),pop(muD,eps)
        return (rateS*ns+rateD*nd)/(rateS+rateD),ns,nd,eps
    N=brentq(lambda n:n-occupation(n)[0],0,2,xtol=1e-12)
    out,ns,nd,eps=occupation(N)
    IS=q*rateS*(ns-N); ID=q*rateD*(N-nd)
    assert abs(IS-ID)<1e-18
    # Independent time-domain population relaxation; time unit 1/(rS+rD).
    traj=solve_ivp(lambda t,n:[occupation(n[0])[0]-n[0]],(0,40),[1.8],
                   rtol=1e-9,atol=1e-11)
    assert abs(traj.y[0,-1]-N)<1e-8
    return dict(V=V,N=N,level_eV=eps,current_A=IS,
                continuity_residual_A=abs(IS-ID),ode_population_error=abs(traj.y[0,-1]-N))
rows=[solve(v) for v in np.linspace(-.3,.3,31)]
assert abs(rows[15]['current_A'])<1e-18

# Exact two-electron Hubbard dimer, t=1, U=4 (dimensionless energies).
# Four spin orbitals: left-up,left-down,right-up,right-down. All six
# two-electron Fock states; fermionic signs retained explicitly.
basis=[s for s in range(16) if s.bit_count()==2]; index={s:i for i,s in enumerate(basis)}
def hop(state,src,dst):
    if not state>>src&1 or state>>dst&1:return None
    sign=(-1)**((state&((1<<src)-1)).bit_count())
    reduced=state^(1<<src)
    sign*=(-1)**((reduced&((1<<dst)-1)).bit_count())
    return reduced|(1<<dst),sign
def dimer(dv,U):
    H=np.zeros((6,6)); nl=np.zeros(6)
    for i,s in enumerate(basis):
        n=[s>>j&1 for j in range(4)]
        nl[i]=n[0]+n[1]
        H[i,i]=dv/2*(2*nl[i]-2)+U*(n[0]*n[1]+n[2]*n[3])
        for src,dst in [(0,2),(2,0),(1,3),(3,1)]:
            out=hop(s,src,dst)
            if out:H[index[out[0]],i]-=out[1]
    ev,vec=np.linalg.eigh(H)
    density=float(np.dot(vec[:,0]**2,nl))
    return ev[0],density
samples=[]
for dv in np.linspace(-5,5,41):
    E,nl=dimer(dv,4.)
    # Doubly occupied lower KS orbital gives nL=1-dvs/sqrt(dvs^2+4).
    dvs=brentq(lambda x:1-x/np.sqrt(x*x+4)-nl,-100,100)
    nks=1-dvs/np.sqrt(dvs*dvs+4)
    assert abs(nks-nl)<1e-12
    # Hellmann-Feynman dE/ddv = nL-1, checked independently.
    derivative=(dimer(dv+1e-4,4)[0]-dimer(dv-1e-4,4)[0])/2e-4
    assert abs(derivative-(nl-1))<1e-8
    samples.append(dict(external_difference=dv,ground_energy=E,left_density=nl,
                        exact_KS_difference=dvs,density_error=abs(nks-nl)))
plt.style.use('dark_background')
fig,ax=plt.subplots(1,2,figsize=(10,4),layout='constrained')
ax[0].plot([x['V'] for x in rows],[x['current_A']*1e9 for x in rows])
ax[0].set(xlabel='Drain bias / V',ylabel='Electron-flux current / nA',title='Self-consistent broadened dot level')
ax[1].plot([x['external_difference'] for x in samples],[x['left_density'] for x in samples],label='Interacting exact ground state')
ax[1].plot([x['external_difference'] for x in samples],
           [1-x['exact_KS_difference']/np.sqrt(x['exact_KS_difference']**2+4) for x in samples],
           '--',label='Density-matched noninteracting system')
ax[1].set(xlabel='External site-energy difference / hopping',ylabel='Left-site electron number',title='Same density, different effective potential')
ax[1].legend(fontsize=8)
fig.savefig(ROOT/'assets/dot-density.svg');plt.close(fig)
report=dict(passed=True,lorentzian_quadrature_difference=max(quadrature_errors),dot=dict(temperature_K=T,bare_level_eV=eps0,
            total_DOS_FWHM_eV=coupling,charging_slope_eV_per_electron=alpha,
            reference_population=N0,samples=rows),
            dimer=dict(hopping=1,U=4,electrons=2,samples=samples),
            limits='Dot is a repulsive mean-field population/rate model, not a Coulomb-blockade master equation or coherent NEGF calculation. The Hubbard dimer is a separate exact finite-dimensional density-matching illustration, not a continuum DFT code or material prediction. Contact rates are independent phenomenological inputs, not identified with the chosen DOS width.')
(ROOT/'dot-dft-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(passed=True,dot_samples=len(rows),dimer_samples=len(samples),
            max_ode_error=max(x['ode_population_error'] for x in rows),
            max_density_error=max(x['density_error'] for x in samples)),indent=2))
