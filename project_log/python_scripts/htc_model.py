"""Hydrothermal carbonization (HTC) energy balance for spent coffee grounds.

All values marked ASSUMED are placeholders: replace with your own data.
Units: energy in MJ, mass in kg, Cp in MJ/(kg*K), temperature in deg C.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Save plots in an outputs folder next to this script.
output_dir = Path(__file__).resolve().parent / "outputs"
output_dir.mkdir(exist_ok=True)

# ---------------- 1. INPUT PARAMETERS ----------------
m = 100.0                 # kg wet coffee grounds (ASSUMED)
MC = 60.0                 # % moisture content, wet basis (ASSUMED)
HHV_initial = 22.0        # MJ/kg dry feedstock (ASSUMED)
Cp_water = 4.18e-3        # MJ/(kg K)
Cp_biomass = 1.5e-3       # MJ/(kg K) dry biomass (ASSUMED)
T_initial = 25.0          # deg C
eta = 0.50                # heat recovery efficiency, 0-1 (ASSUMED)

# Experimental data points (ASSUMED, replace with measured data)
T_data = np.array([180, 200, 220, 240, 260])
Y_data = np.array([0.62, 0.55, 0.50, 0.46, 0.43])
HHV_data = np.array([24.5, 26.0, 27.5, 28.5, 29.5])

# Temperature grid (linear interpolation between data points)
T_grid = np.arange(180, 261, 5)


def energy_balance(m, MC, eta, T=T_grid):
    # 2. Initial masses
    m_dry = m * (1 - MC / 100)
    m_water = m - m_dry
    # 3. Hydrochar production
    Y = np.interp(T, T_data, Y_data)
    m_hc = m_dry * Y
    # 4. Hydrochar energy
    HHV = np.interp(T, T_data, HHV_data)
    E_hc = m_hc * HHV
    # 5. Process energy
    dT = T - T_initial
    Q_total = m_water * Cp_water * dT + m_dry * Cp_biomass * dT
    Q_req = Q_total * (1 - eta)
    # 6. Net energy
    net = E_hc - Q_req
    return dict(T=T, Y=Y, HHV=HHV, m_hc=m_hc, E_hc=E_hc, Q_req=Q_req, net=net)


# ---------------- 2-7. BASE CASE ----------------
base = energy_balance(m, MC, eta)
i = int(np.argmax(base["net"]))
opt_T = base["T"][i]

# ---------------- 8. SENSITIVITY ANALYSIS ----------------
MC_list = [50, 55, 60, 65, 70]
eta_list = [0.0, 0.25, 0.50, 0.75, 0.90]
sens_net = np.zeros((len(MC_list), len(eta_list)))
sens_T = np.zeros_like(sens_net)
for a, mc in enumerate(MC_list):
    for b, e in enumerate(eta_list):
        r = energy_balance(m, mc, e)
        k = int(np.argmax(r["net"]))
        sens_net[a, b] = r["net"][k]
        sens_T[a, b] = r["T"][k]

print("\nSensitivity: maximum net energy (MJ) [optimal T in C]")
print("MC(%) \\ eta " + "".join(f"{e:>14.2f}" for e in eta_list))
for a, mc in enumerate(MC_list):
    print(f"{mc:>11} " + "".join(f"{sens_net[a, b]:>8.1f} [{sens_T[a, b]:.0f}]" for b in range(len(eta_list))))

# ---------------- 9. PLOTS ----------------
fig, ax = plt.subplots(2, 2, figsize=(11, 8))
ax[0, 0].plot(base["T"], base["Y"] * 100, "o-")
ax[0, 0].set(title="Hydrochar yield", xlabel="T (°C)", ylabel="Yield (%)")
ax[0, 1].plot(base["T"], base["HHV"], "o-", color="tab:green")
ax[0, 1].set(title="Hydrochar heating value", xlabel="T (°C)", ylabel="HHV (MJ/kg)")
ax[1, 0].plot(base["T"], base["Q_req"], "o-", color="tab:red")
ax[1, 0].set(title="Process energy required", xlabel="T (°C)", ylabel="Q_required (MJ)")
ax[1, 1].plot(base["T"], base["net"], "o-", color="tab:purple")
ax[1, 1].axvline(opt_T, ls="--", color="gray", label=f"Optimum {opt_T:.0f} °C")
ax[1, 1].set(title="Net energy recovery", xlabel="T (°C)", ylabel="Net energy (MJ)")
ax[1, 1].legend()
for a in ax.flat:
    a.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(output_dir / "hydrochar_plots.png", dpi=150)

fig2, ax2 = plt.subplots(figsize=(6, 4))
for b, e in enumerate(eta_list):
    ax2.plot(MC_list, sens_net[:, b], "o-", label=f"η = {e:.2f}")
ax2.set(title="Sensitivity of max net energy", xlabel="Moisture content (%)", ylabel="Max net energy (MJ)")
ax2.legend(); ax2.grid(alpha=0.3)
fig2.tight_layout()
fig2.savefig(output_dir / "hydrochar_sensitivity.png", dpi=150)

# ---------------- 10. FINAL RESULTS ----------------
print("\n=== RESULTS (base case) ===")
print(f"Optimal processing temperature : {opt_T:.0f} °C")
print(f"Hydrochar produced             : {base['m_hc'][i]:.2f} kg")
print(f"Hydrochar heating value        : {base['HHV'][i]:.2f} MJ/kg")
print(f"Process energy required        : {base['Q_req'][i]:.2f} MJ")
print(f"Maximum net energy recovery    : {base['net'][i]:.2f} MJ")
