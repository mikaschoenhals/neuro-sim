# neuro-sim

Simulationen neuronaler Modelle (u. a. LIF-Neuron mit ultraschall-aktiviertem Piezo1-Strom).

## Projektstruktur (3-Schichten-Architektur)

- `src/neuro_sim/` – Wiederverwendbare Simulationsmodule und Kernkomponenten.
- `experiments/` – Nummerierte bzw. eigenständige Einzelexperimente.
- `results/` – Gespeicherte Outputs (Plots, Messdaten, Exportdateien).

## Ausführung

Virtuelle Umgebung (`.venv`) aktivieren und das Experiment aus dem Repository-Root starten:

```powershell
.\.venv\Scripts\Activate.ps1
python experiments/lif_piezo.py
```
