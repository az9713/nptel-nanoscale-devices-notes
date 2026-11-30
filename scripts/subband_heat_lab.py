"""Conserving contact heat and finite-temperature subband checks."""
import json
from pathlib import Path
import numpy as np
from scipy.constants import e,h,hbar,m_e,k
from scipy.special import expit
from scipy.integrate import quad
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
heat=[]
for name,K in [('constant',lambda E:4.),('filter',lambda E:np.exp(-((E-.08)/.014)**2))]:
    # Energies in eV; each energy integration carries an explicit eV-to-J.
    particle=2*e/h*quad(K,0,.1,epsabs=1e-12)[0]
    energy=2*e*e/h*quad(lambda E:E*K(E),0,.1,epsabs=1e-12)[0]
    drain=energy;source=.1*e*particle-energy;total=.1*e*particle
    assert abs((source+drain)/total-1)<1e-12
    heat.append(dict(spectrum=name,current_A=e*particle,source_heat_W=source,drain_heat_W=drain,total_power_W=total,drain_fraction=drain/total))
assert abs(heat[0]['drain_fraction']-.5)<1e-12 and heat[1]['drain_fraction']>.75
mass=.2*m_e;thickness=5e-9
edges=hbar*hbar*np.pi*np.pi*np.arange(1,5)**2/(2*mass*thickness**2)/e
temp=300;thermal=k*temp/e;mu=.35
# Exact finite-temperature integral of each perfectly transmitting 1D step.
direct=sum(quad(lambda E:expit((mu-E)/thermal)*expit((E-mu)/thermal)/thermal,float(edge),2.,epsabs=1e-11)[0] for edge in edges)
analytic=float(np.sum(expit((mu-edges)/thermal)))
assert abs(direct-analytic)<1e-10
g=mass/(np.pi*hbar*hbar)
ns=g*k*temp*np.logaddexp(0,(mu-edges)/thermal)
nsdirect=np.array([g*e*quad(lambda E:expit((mu-E)/thermal),float(edge),2.,epsabs=1e-12)[0] for edge in edges])
assert np.max(abs(ns-nsdirect)/(ns+1))<1e-7
report=dict(passed=True,contact_heat=heat,subbands=dict(thickness_nm=5,mass_me=.2,edges_eV=edges.tolist(),temperature_K=temp,mu_eV=mu,wire_G_over_G0=analytic,quadrature_G_over_G0=direct,sheet_population_m2=ns.tolist()))
(ROOT/'subband-heat-checks.json').write_text(json.dumps(report,indent=2)+'\n')
plt.rcParams.update({'figure.facecolor':'#101722','axes.facecolor':'#101722','text.color':'#e4eaf1','axes.labelcolor':'#e4eaf1','xtick.color':'#bac8d8','ytick.color':'#bac8d8','axes.edgecolor':'#71849b','font.size':11,'svg.fonttype':'none'})
fig,ax=plt.subplots(1,2,figsize=(11,4.2),layout='constrained')
positions=np.arange(2);source=[x['source_heat_W']/x['total_power_W'] for x in heat];drain=[x['drain_fraction'] for x in heat]
ax[0].bar(positions,source,color='#84b6ff',label='source reservoir')
ax[0].bar(positions,drain,bottom=source,color='#ffbf70',label='drain reservoir')
ax[0].set(xticks=positions,xticklabels=['Flat transmission','Energy filter'],ylabel='Fraction of electrical power',ylim=(0,1.02))
ax[0].legend(facecolor='#101722',labelcolor='#e4eaf1',fontsize=9)
mus=np.linspace(0,.8,500)
for T,col in [(10,'#65dbc5'),(300,'#84b6ff')]:
    gg=np.sum(expit((mus[:,None]-edges[None,:])/(k*T/e)),axis=1)
    ax[1].plot(mus,gg,color=col,label=f'{T} K')
ax[1].set(xlabel='Chemical potential above unconfined edge (eV)',ylabel='Wire conductance / G0')
ax[1].legend(facecolor='#101722',labelcolor='#e4eaf1',fontsize=9)
for a in ax:a.grid(alpha=.17)
fig.savefig(ROOT/'assets/subband-heat.svg');plt.close(fig)
print(json.dumps(report,indent=2))
