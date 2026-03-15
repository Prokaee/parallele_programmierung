import matplotlib.pyplot as plt
import numpy as np

threads = np.arange(1, 13)

# --- Data from omp_results.txt (no optimization) ---
slow_no_opt = [0.9658, 3.3507, 4.3578, 4.2595, 5.1270, 10.4059, 10.9090, 11.2047, 11.9700, 12.6891, 12.3435, 12.6538]
medium_no_opt = [0.4173, 1.5603, 1.7168, 1.8171, 1.9243, 2.1583, 2.0211, 2.0405, 1.9829, 2.0051, 2.1475, 1.7906]
fast_no_opt = [0.1551, 0.0777, 0.0518, 0.0393, 0.0323, 0.0270, 0.0233, 0.0204, 0.0184, 0.0164, 0.0150, 0.0138]

# --- Data from omp__opt_results.txt (-O3 -march=native) ---
slow_opt = [0.9656, 3.0464, 5.0930, 5.0103, 4.9167, 10.5631, 12.2574, 11.6788, 12.3813, 12.6694, 12.9335, 13.0385]
medium_opt = [0.4172, 1.6620, 1.9027, 2.0436, 2.1044, 2.3460, 2.5173, 2.1756, 2.2493, 2.1427, 1.9873, 1.9672]
fast_opt = [0.0000, 0.0001, 0.0001, 0.0002, 0.0002, 0.0003, 0.0002, 0.0003, 0.0003, 0.0003, 0.0004, 0.0004]

# ============================================================
# Figure 1: Execution time comparison (no optimization)
# ============================================================
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(threads, slow_no_opt, 'o-', label='slow (critical per iteration)', color='#e74c3c', linewidth=2)
ax.plot(threads, medium_no_opt, 's-', label='medium (atomic per iteration)', color='#f39c12', linewidth=2)
ax.plot(threads, fast_no_opt, '^-', label='fast (local sum + critical)', color='#27ae60', linewidth=2)
ax.set_xlabel('Number of Threads', fontsize=12)
ax.set_ylabel('Execution Time [s]', fontsize=12)
ax.set_title('Execution Time vs. Threads (without optimization)', fontsize=13)
ax.set_xticks(threads)
ax.legend(fontsize=10)
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig('plot_time_no_opt.pdf')
fig.savefig('plot_time_no_opt.png', dpi=150)
print("Saved plot_time_no_opt.pdf/png")

# ============================================================
# Figure 2: Execution time comparison (-O3)
# ============================================================
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(threads, slow_opt, 'o-', label='slow (critical per iteration)', color='#e74c3c', linewidth=2)
ax.plot(threads, medium_opt, 's-', label='medium (atomic per iteration)', color='#f39c12', linewidth=2)
ax.plot(threads, fast_opt, '^-', label='fast (local sum + critical)', color='#27ae60', linewidth=2)
ax.set_xlabel('Number of Threads', fontsize=12)
ax.set_ylabel('Execution Time [s]', fontsize=12)
ax.set_title('Execution Time vs. Threads (with -O3 -march=native)', fontsize=13)
ax.set_xticks(threads)
ax.legend(fontsize=10)
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig('plot_time_opt.pdf')
fig.savefig('plot_time_opt.png', dpi=150)
print("Saved plot_time_opt.pdf/png")

# ============================================================
# Figure 3: Speedup (no optimization)
# ============================================================
speedup_slow = [slow_no_opt[0] / t for t in slow_no_opt]
speedup_medium = [medium_no_opt[0] / t for t in medium_no_opt]
speedup_fast = [fast_no_opt[0] / t for t in fast_no_opt]

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(threads, threads, 'k--', label='Ideal (linear)', alpha=0.4, linewidth=1.5)
ax.plot(threads, speedup_slow, 'o-', label='slow', color='#e74c3c', linewidth=2)
ax.plot(threads, speedup_medium, 's-', label='medium', color='#f39c12', linewidth=2)
ax.plot(threads, speedup_fast, '^-', label='fast', color='#27ae60', linewidth=2)
ax.set_xlabel('Number of Threads', fontsize=12)
ax.set_ylabel('Speedup  $S = T_1 / T_p$', fontsize=12)
ax.set_title('Speedup vs. Threads (without optimization)', fontsize=13)
ax.set_xticks(threads)
ax.legend(fontsize=10)
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig('plot_speedup.pdf')
fig.savefig('plot_speedup.png', dpi=150)
print("Saved plot_speedup.pdf/png")

# ============================================================
# Figure 4: Efficiency (no optimization)
# ============================================================
eff_slow = [s / p for s, p in zip(speedup_slow, threads)]
eff_medium = [s / p for s, p in zip(speedup_medium, threads)]
eff_fast = [s / p for s, p in zip(speedup_fast, threads)]

fig, ax = plt.subplots(figsize=(8, 5))
ax.axhline(y=1.0, color='k', linestyle='--', alpha=0.4, linewidth=1.5, label='Ideal (100%)')
ax.plot(threads, eff_slow, 'o-', label='slow', color='#e74c3c', linewidth=2)
ax.plot(threads, eff_medium, 's-', label='medium', color='#f39c12', linewidth=2)
ax.plot(threads, eff_fast, '^-', label='fast', color='#27ae60', linewidth=2)
ax.set_xlabel('Number of Threads', fontsize=12)
ax.set_ylabel('Efficiency  $E = S / p$', fontsize=12)
ax.set_title('Parallel Efficiency vs. Threads (without optimization)', fontsize=13)
ax.set_xticks(threads)
ax.set_ylim(-0.1, 1.15)
ax.legend(fontsize=10)
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig('plot_efficiency.pdf')
fig.savefig('plot_efficiency.png', dpi=150)
print("Saved plot_efficiency.pdf/png")

plt.close('all')
print("Done.")
