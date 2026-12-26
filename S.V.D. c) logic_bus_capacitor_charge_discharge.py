# Name: Charge_and_Discharge_C_bank1

import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# CIRCUIT 1 PARAMETERS: C_bank,1 (Appendix S.V.D)
# ==========================================
V_peak = 25.0       # Peak voltage induced by the generator (V)
V_d = 1.4           # Voltage drop across 1N4148 bridge rectifier (2 diodes in series)
V_eff = V_peak - V_d # Effective voltage after rectification (23.6 V)
R_lim = 47e3        # Limiting resistor (47 kOhm)
C_bank1 = 220e-6    # Bank 1 capacitance (220 uF)
V_zener1 = 12.0     # Zener regulation voltage (12 V)

tau_charge = R_lim * C_bank1  # Charging time constant = 10.34 s

# Time to reach the 12 V Zener threshold: V(t) = V_eff * (1 - exp(-t/tau))
t_clamp1 = -tau_charge * np.log(1 - V_zener1 / V_eff)

# Charge Simulation (0 to 15 seconds)
t_c1 = np.linspace(0, 15, 1000)
v_c1 = V_eff * (1 - np.exp(-t_c1 / tau_charge))
v_c1 = np.minimum(v_c1, V_zener1)  # Clamping by 12 V Zener diode

# Discharge Simulation during Kirchhoff bridge activation window
# At nominal 9.0 V, the active bridge draws I1 = 165.69 mA -> R_eq = 9.0 / 0.16569 = 54.32 Ohm
R_eq_bridge = 9.0 / 0.16569
tau_discharge1 = R_eq_bridge * C_bank1  # ~ 11.95 ms

t_d1 = np.linspace(0, 0.04, 1000)  # 40 ms window
v_d1 = V_zener1 * np.exp(-t_d1 / tau_discharge1)

# ==========================================
# FIGURE GENERATION (2 PANELS)
# ==========================================
plt.rcParams['savefig.dpi'] = 300
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5), dpi=100)
fig.suptitle('Circuit 1 ($C_{bank,1}$ — 12 V / 9 V Logic Control Bus) in UHV', fontsize=13, fontweight='bold')

# Panel 1: Charge
ax1.plot(t_c1, v_c1, color='#1f77b4', linewidth=2.2, label='Voltage across $C_{bank,1}$ ($220\\,\\mu\\mathrm{F}$)')
ax1.axhline(V_zener1, color='#d62728', linestyle='--', linewidth=1.2, label='Zener Cutoff ($12.0\\,\\mathrm{V}$)')
ax1.axvline(t_clamp1, color='gray', linestyle=':', linewidth=1.2, label=f'Regulation ($t = {t_clamp1:.2f}\\,\\mathrm{{s}}$)')
ax1.set_title('Charging Phase ($R_{lim} = 47\\,\\mathrm{k}\\Omega$, $\\tau = 10.34\\,\\mathrm{s}$)')
ax1.set_xlabel('Time (s)')
ax1.set_ylabel('Terminal Voltage (V)')
ax1.set_xlim(0, 15)
ax1.set_ylim(0, 14)
ax1.grid(True, linestyle='--', alpha=0.5)
ax1.legend(loc='lower right')

# Panel 2: Discharge
ax2.plot(t_d1 * 1000, v_d1, color='#ff7f0e', linewidth=2.2, label='Discharge into active bridge ($I_1 \\approx 165.7\\,\\mathrm{mA}$)')
ax2.axhline(9.0, color='#2ca02c', linestyle='--', linewidth=1.2, label='DC-DC B1209S Output ($9.0\\,\\mathrm{V}$)')
ax2.set_title('Discharge Phase in Kirchhoff Bridge ($\\tau_{disch} \\approx 11.95\\,\\mathrm{ms}$)')
ax2.set_xlabel('Time (ms)')
ax2.set_ylabel('Terminal Voltage (V)')
ax2.set_xlim(0, 40)
ax2.set_ylim(0, 14)
ax2.grid(True, linestyle='--', alpha=0.5)
ax2.legend(loc='upper right')

plt.tight_layout()
plt.show()
