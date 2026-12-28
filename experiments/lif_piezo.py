import os
import numpy as np
import matplotlib.pyplot as plt

# --- Simulationsparameter ---
dt = 0.1          # Zeitschritt [ms]
T = 200.0         # Gesamtdauer [ms]
time = np.arange(0, T, dt)

# --- LIF-Neuron Parameter ---
V_rest = -70.0    # Ruhepotenzial [mV]
V_reset = -75.0   # Reset-Potenzial nach Spike [mV]
V_th = -55.0      # Feuerschwelle [mV]
tau_m = 20.0      # Membranzeitkonstante [ms]
R_m = 10.0        # Membranwiderstand [MOhm]
t_ref = 2.0       # Refraktärzeit [ms]
I_base = 0.0      # Basisstrom [nA]

# --- Ultraschall & Piezo1 Parameter ---
us_start = 50.0   # Puls-Start [ms]
us_end = 130.0    # Puls-Ende [ms]
I_us_amp = 1.0    # Ultraschall-Intensität (normiert)
I_max = 3.0       # Maximaler Piezo1-Strom [nA]
I_50 = 0.5        # Halbsättigungs-Intensität
n_hill = 2.0      # Hill-Koeffizient (Steilheit)

# Ultraschall-Pulsprofil
I_us = np.where((time >= us_start) & (time <= us_end), I_us_amp, 0.0)

# Piezo1-Strom über Hill-Funktion
I_piezo = I_max * (I_us**n_hill) / (I_us**n_hill + I_50**n_hill)

# --- Simulation (Explizites Euler-Verfahren) ---
V = np.full_like(time, V_rest)
spikes = []
ref_until = -1.0

for i in range(1, len(time)):
    t = time[i]
    if t < ref_until:
        V[i] = V_reset
        continue

    dV = (-(V[i - 1] - V_rest) + R_m * (I_base + I_piezo[i])) / tau_m
    V[i] = V[i - 1] + dV * dt

    if V[i] >= V_th:
        V[i - 1] = 20.0          # Visuelle Spike-Spitze für den Plot
        V[i] = V_reset
        spikes.append(t)
        ref_until = t + t_ref

print(f"Anzahl Spikes: {len(spikes)} | Zeitpunkte [ms]: {[round(s, 1) for s in spikes]}")

# --- Plotten & Speichern ---
os.makedirs("plots", exist_ok=True)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 6), sharex=True, gridspec_kw={"height_ratios": [3, 1]})

ax1.plot(time, V, label="Membranpotenzial V(t)", color="#1f77b4")
ax1.axhline(V_th, color="red", linestyle="--", linewidth=1, label="Schwelle (-55 mV)")
ax1.set_ylabel("V [mV]")
ax1.set_title("LIF-Neuron mit ultraschall-aktiviertem Piezo1-Strom")
ax1.legend(loc="upper right")
ax1.grid(True, alpha=0.3)

ax2.plot(time, I_piezo, color="#ff7f0e", label="Piezo1-Strom [nA]")
ax2.fill_between(time, 0, I_piezo, color="#ff7f0e", alpha=0.2)
ax2.set_xlabel("Zeit [ms]")
ax2.set_ylabel("I [nA]")
ax2.legend(loc="upper right")
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("plots/lif_piezo_demo.png", dpi=150)
plt.show()