"""
TForce Freight Canada
Project 2: CUSMA Tariff Preference Classification & Duty Savings
Chart Type: HS Classification & Duty Savings (Pair C)
Seed: 1133
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1133)
chapters = ["Ch.48\nPaper","Ch.76\nAluminum","Ch.85\nElectronics","Ch.39\nPlastics","Ch.72\nSteel","Ch.84\nMachinery","Ch.73\nSteel Art.","Ch.87\nAutomotive"]
shipments = [180, 320, 480, 640, 980, 1400, 1600, 2800]
mfn_rates = [6.0, 6.5, 5.5, 6.5, 6.5, 2.5, 3.5, 6.5]
cusma_rates = [0.0]*8

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)

ax1.set_facecolor(LGREY)
y_pos = np.arange(len(chapters))
bars = ax1.barh(y_pos, shipments, color=NAVY, zorder=3)
ax1.set_yticks(y_pos); ax1.set_yticklabels(chapters, fontsize=8)
ax1.set_title("Annual Shipment Volume by HS Chapter", fontsize=10, fontweight='bold', color=NAVY)
ax1.set_xlabel("Annual Shipments", fontsize=8, color=SLATE)
for bar, val in zip(bars, shipments):
    ax1.text(bar.get_width()+15, bar.get_y()+bar.get_height()/2, f'{val:,}', va='center', fontsize=7, color=NAVY, fontweight='bold')
ax1.grid(axis='x', alpha=0.4, zorder=0)

ax2.set_facecolor(LGREY)
x = np.arange(len(chapters)); w = 0.35
ax2.bar(x-w/2, mfn_rates, w, label='MFN Rate %', color=AMBER, zorder=3)
ax2.bar(x+w/2, cusma_rates, w, label='CUSMA Rate % (0%)', color=TEAL, zorder=3)
for i,(m,c) in enumerate(zip(mfn_rates,cusma_rates)):
    ax2.text(i-w/2, m+0.1, f'{m}%', ha='center', fontsize=6.5, color=AMBER, fontweight='bold')
    ax2.text(i+w/2, c+0.1, f'{c:.0f}%', ha='center', fontsize=6.5, color=TEAL, fontweight='bold')
ax2.set_title("MFN vs. CUSMA Duty Rate Comparison", fontsize=10, fontweight='bold', color=NAVY)
ax2.set_xticks(x); ax2.set_xticklabels([c.split('\n')[0] for c in chapters], fontsize=7, rotation=30)
ax2.set_ylabel("Duty Rate (%)", fontsize=8, color=SLATE)
ax2.legend(fontsize=7); ax2.grid(axis='y', alpha=0.4, zorder=0)

fig.suptitle("TForce Freight Canada -- CUSMA Tariff Preference Classification & Duty Savings", fontsize=11, fontweight='bold', color=NAVY, y=1.01)
plt.tight_layout()
plt.savefig("chart_p2.png", dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print("chart_p2.png saved.")
