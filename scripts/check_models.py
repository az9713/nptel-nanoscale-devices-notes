import math,json,pathlib
q=1.602176634e-19
h=6.62607015e-34
me=9.1093837139e-31
hb=h/(2*math.pi)
G0=2*q*q/h
out={'zero_scattering_probability':[math.exp(-10),math.exp(-.1)],'half_probability_length_nm':100*math.log(2),'conductance_quantum_S':G0,'resistance_quantum_ohm':1/G0,'three_mode_T08_resistance_ohm':1/(G0*3*.8),'three_mode_T08_current_at_1mV_A':G0*3*.8*.001,'electron_energy_k1nm_eV':hb*hb*1e18/(2*me*q),'electron_velocity_k1nm_ms':hb*1e9/me}
assert abs(out['zero_scattering_probability'][1]-.904837418)<1e-8
assert 12906<out['resistance_quantum_ohm']<12907
assert .038<out['electron_energy_k1nm_eV']<.039
print(json.dumps(out,indent=2))
pathlib.Path(__file__).resolve().parents[1].joinpath('numerical-checks.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
