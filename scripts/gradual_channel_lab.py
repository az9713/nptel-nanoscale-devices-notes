"""Check channel potential with ODE integration and charge conservation."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.constants import epsilon_0,k,e
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
W=1e-6;L=1e-6;mu=.03;cox=3.9*epsilon_0/2e-9;over=.5
rows=[]
for drain in [.1,.3,.49,.5]:
    A=over*drain-drain*drain/2
    current=W/L*mu*cox*A
    x=np.linspace(0,.98*L,300)
    sol=solve_ivp(lambda xx,V:[current/(W*mu*cox*(over-V[0]))],[0,float(x[-1])],[0.],t_eval=x,rtol=1e-12,atol=1e-14,max_step=L/200)
    analytic=over-np.sqrt(over*over-2*A*x/L)
    error=float(np.max(abs(sol.y[0]-analytic)))
    assert error<1e-8
    rows.append(dict(drain_V=drain,current_A=current,max_ODE_potential_error_V=error,source_field_magnitude_V_m=A/(L*over)))
inventory=quad(lambda s:np.sqrt(1-s),0,1,epsabs=1e-12)[0]
assert abs(inventory-2/3)<1e-12
result=dict(passed=True,parameters=dict(width_m=W,length_m=L,mobility_m2_Vs=mu,oxide_thickness_nm=2,oxide_relative_permittivity=3.9,Cox_F_m2=cox,overdrive_V=over),profiles=rows,pinch_off_normalized_charge_inventory=inventory,thermal_limit_300K_mV_decade=np.log(10)*k*300/e*1000)
(ROOT/'gradual-channel-checks.json').write_text(json.dumps(result,indent=2)+'\n')
plt.rcParams.update({'figure.facecolor':'#101722','axes.facecolor':'#101722','text.color':'#e4eaf1','axes.labelcolor':'#e4eaf1','xtick.color':'#bac8d8','ytick.color':'#bac8d8','axes.edgecolor':'#71849b','font.size':11,'svg.fonttype':'none'})
fig,ax=plt.subplots(1,2,figsize=(11,4.2),layout='constrained')
xx=np.linspace(0,.99,400)
for v,col in [(.1,'#65dbc5'),(.3,'#84b6ff'),(.5,'#ffbf70')]:
    A=over*v-v*v/2
    vv=over-np.sqrt(over*over-2*A*xx)
    ax[0].plot(xx,vv,color=col,label=f'Drain {v:.1f} V')
    ax[1].plot(xx,A/np.sqrt(over*over-2*A*xx),color=col,label=f'Drain {v:.1f} V')
ax[0].set(xlabel='Position x / L',ylabel='Channel potential V(x) (V)')
ax[1].set(xlabel='Position x / L',ylabel='Longitudinal field magnitude × L (V)',ylim=(0,2.55))
for a in ax:a.grid(alpha=.17);a.legend(facecolor='#101722',labelcolor='#e4eaf1',fontsize=9)
fig.savefig(ROOT/'assets/gradual-channel.svg');plt.close(fig)
print(json.dumps(result,indent=2))
