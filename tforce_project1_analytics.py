"""
TForce Freight Canada
Project 1: US-Canada LTL Trade Compliance & Documentation Accuracy
Chart Type: Trade Compliance & Documentation (Pair D)
Seed: 1132
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1132)
months = np.arange(1, 25)

base_c = 91.7
noise_c = rng.uniform(-0.4, 0.4, 24)
compliance = base_c + noise_c
compliance[1]  = 91.0
compliance[20] = 92.4
compliance = np.clip(compliance, 90.2, 93.2)

base_e = 7.1
noise_e = rng.uniform(-0.25, 0.25, 24)
errors = base_e + noise_e
errors[1]  = 8.1
errors[20] = 6.4
errors = np.clip(errors, 5.9, 8.8)
for i in range(24): errors[i] -= i * 0.032

highlight_e = [AMBER if i == 1 else (TEAL if i == 20 else SLATE) for i in range(24)]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)

ax1.set_facecolor(LGREY)
ax1.plot(months, compliance, color=TEAL, linewidth=2, marker='o', markersize=3, label='Compliance Rate', zorder=3)
ax1.axhline(92, color=RED, linestyle='--', linewidth=1.5, label='92% Target', zorder=4)
ax1.annotate("Feb Y1\n91.0%", xy=(2, compliance[1]), xytext=(4, 90.6), fontsize=7, color=RED, fontweight='bold', arrowprops=dict(arrowstyle='->', color=RED, lw=1))
ax1.annotate("Sep Y2\n92.4%", xy=(21, compliance[20]), xytext=(18, 92.7), fontsize=7, color=TEAL, fontweight='bold', arrowprops=dict(arrowstyle='->', color=TEAL, lw=1))
ax1.set_title("Monthly Trade Compliance Rate", fontsize=10, fontweight='bold', color=NAVY)
ax1.set_xlabel("Month", fontsize=8, color=SLATE); ax1.set_ylabel("Compliance Rate (%)", fontsize=8, color=SLATE)
ax1.set_ylim(89.5, 93.5); ax1.set_xticks(months); ax1.set_xticklabels([f"M{m}" for m in months], fontsize=6, rotation=45)
ax1.legend(fontsize=7); ax1.grid(axis='y', alpha=0.4, zorder=0)

ax2.set_facecolor(LGREY)
ax2.bar(months, errors, color=highlight_e, width=0.7, zorder=3)
ax2.axvline(16, color=NAVY, linestyle=':', linewidth=1.2, alpha=0.7, label='M16 Protocol')
ax2.axvline(24, color=SLATE, linestyle=':', linewidth=1.2, alpha=0.7, label='M33 Protocol*')
ax2.annotate("Feb Y1 Peak\n8.1%", xy=(2, 8.1), xytext=(4, 8.2), fontsize=7, color=AMBER, fontweight='bold')
ax2.annotate("Sep Y2 Best\n6.4%", xy=(21, errors[20]), xytext=(18, 6.1), fontsize=7, color=TEAL, fontweight='bold')
ax2.set_title("Monthly Documentation Error Rate", fontsize=10, fontweight='bold', color=NAVY)
ax2.set_xlabel("Month", fontsize=8, color=SLATE); ax2.set_ylabel("Error Rate (%)", fontsize=8, color=SLATE)
ax2.set_ylim(5.0, 9.2); ax2.set_xticks(months); ax2.set_xticklabels([f"M{m}" for m in months], fontsize=6, rotation=45)
ax2.legend(fontsize=7); ax2.grid(axis='y', alpha=0.4, zorder=0)

fig.suptitle("TForce Freight Canada -- US-Canada LTL Trade Compliance & Documentation Accuracy", fontsize=11, fontweight='bold', color=NAVY, y=1.01)
plt.tight_layout()
plt.savefig("chart_p1.png", dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print("chart_p1.png saved.")
