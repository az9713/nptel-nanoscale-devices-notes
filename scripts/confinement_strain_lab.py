"""Airy levels against grid refinement and multivalley population accounting."""
import json
from pathlib import Path
import numpy as np
from scipy.constants import hbar,m_e,e,k
from scipy.special import ai_zeros
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
mass=.9*m_e;field=1e7;extent=40e-9
airy=-ai_zeros(3)[0]*(hbar*hbar/(2*mass))**(1/3)*(e*field)**(2/3)/e
errors=[]
for count in [350,700]:
    dy=extent/(count+1);y=np.arange(1,count+1)*dy
    c=hbar*hbar/(2*mass*dy*dy)/e
    values=eigh_tridiagonal(2*c+field*y,np.full(count-1,-c),select='i',select_range=(0,2))[0]
    error=float(np.max(abs(values-airy)));errors.append(error)
assert errors[1]<errors[0]/3.8
T=300.;kt=k*T;t=5e-9;target=1e16
groups=[dict(name='normal valleys',gv=2,my=.9,mx=.19,mz=.19,shift=False),dict(name='x valleys',gv=2,my=.19,mx=.9,mz=.19,shift=True),dict(name='z valleys',gv=2,my=.19,mx=.19,mz=.9,shift=True)]
def populations(mu,delta):
    out=[]
    for group in groups:
        edge=hbar*hbar*np.pi*np.pi*np.arange(1,9)**2/(2*group['my']*m_e*t*t)+(delta*e if group['shift'] else 0)
        dos=group['gv']*np.sqrt(group['mx']*group['mz'])*m_e/(np.pi*hbar*hbar)
        out.append(float(np.sum(dos*kt*np.logaddexp(0,(mu*e-edge)/kt))))
    return out
rows=[]
for delta in [0,.05]:
    mu=brentq(lambda z:sum(populations(z,delta))-target,-.5,.5)
    densities=populations(mu,delta);inverse_mass=sum(n/g['mx'] for n,g in zip(densities,groups))/target
    assert abs(sum(densities)/target-1)<1e-10
    rows.append(dict(upper_valley_shift_eV=delta,mu_eV=mu,populations_m2=densities,normal_valley_fraction=densities[0]/target,equal_tau_conductivity_mass_me=1/inverse_mass))
report=dict(passed=True,triangular=dict(field_V_m=field,normal_mass_me=.9,airy_levels_eV=airy.tolist(),grid_max_errors_eV=errors,refinement_ratio=errors[0]/errors[1]),box_example=dict(thickness_nm=5,heavy_ground_eV=hbar*hbar*np.pi*np.pi/(2*.9*m_e*t*t)/e,light_ground_eV=hbar*hbar*np.pi*np.pi/(2*.19*m_e*t*t)/e),valley_repopulation=rows,limits='Strain represented only by a chosen valley-edge shift; masses and relaxation times held fixed. Not a microscopic strain or scattering calculation.')
(ROOT/'confinement-strain-checks.json').write_text(json.dumps(report,indent=2)+'\n')
plt.rcParams.update({'figure.facecolor':'#101722','axes.facecolor':'#101722','text.color':'#e4eaf1','axes.labelcolor':'#e4eaf1','xtick.color':'#bac8d8','ytick.color':'#bac8d8','axes.edgecolor':'#71849b','font.size':11,'svg.fonttype':'none'})
fig,ax=plt.subplots(1,2,figsize=(11,4.2),layout='constrained')
yy=np.linspace(0,15,300);ax[0].plot(yy,field*yy*1e-9,color='#84b6ff',label='linear potential')
for i,value in enumerate(airy):ax[0].hlines(value,0,value/(field*1e-9),color=['#65dbc5','#ffbf70','#c49dff'][i],label=f'Airy level {i+1}')
ax[0].set(xlabel='Distance from hard interface (nm)',ylabel='Confinement energy (eV)',ylim=(0,.15));ax[0].legend(facecolor='#101722',labelcolor='#e4eaf1',fontsize=8)
xx=np.arange(3);width=.34
for j,row in enumerate(rows):ax[1].bar(xx+(j-.5)*width,np.array(row['populations_m2'])/target,width,label=f'Upper valleys shifted {row["upper_valley_shift_eV"]:.2f} eV')
ax[1].set(xticks=xx,xticklabels=['normal pair','x pair','z pair'],ylabel='Fraction of fixed total sheet population',ylim=(0,1));ax[1].legend(facecolor='#101722',labelcolor='#e4eaf1',fontsize=8)
for a in ax:a.grid(alpha=.17)
fig.savefig(ROOT/'assets/confinement-strain.svg');plt.close(fig)
print(json.dumps(report,indent=2))
