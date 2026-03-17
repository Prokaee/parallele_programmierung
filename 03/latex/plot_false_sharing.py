import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

# Data from SLURM compute node benchmarks (avg of 3 runs)
labels = ['false_sharing\n(adjacent)', 'false_sharing_2\n(padded)']

same_socket = [0.3116, 0.2059]
cross_socket = [0.3900, 0.2058]

x = np.arange(len(labels))
width = 0.3

fig, ax = plt.subplots(figsize=(7, 4))
bars1 = ax.bar(x - width/2, same_socket, width, label='Same socket (cores 0-5)', color='#4C72B0')
bars2 = ax.bar(x + width/2, cross_socket, width, label='Cross socket (cores 0,1,2 + 6,7,8)', color='#DD8452')

ax.set_ylabel('Time [s]')
ax.set_title('False Sharing: Execution Time (6 threads, N=100M)')
ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.legend()
ax.set_ylim(0, 0.5)

for bars in [bars1, bars2]:
    for bar in bars:
        h = bar.get_height()
        ax.annotate(f'{h:.3f}s', xy=(bar.get_x() + bar.get_width()/2, h),
                    xytext=(0, 3), textcoords="offset points", ha='center', fontsize=9)

plt.tight_layout()
plt.savefig('/scratch/cb761055/parallele_programmierung/03/plot_false_sharing.pdf')

# Cache misses plot
fig2, ax2 = plt.subplots(figsize=(7, 4))

cache_labels = ['L1-dcache-load\nmisses', 'L1-dcache-store\nmisses']
fs1_vals = [16802236, 7203219]
fs2_vals = [10952, 1005]

x2 = np.arange(len(cache_labels))
bars1 = ax2.bar(x2 - width/2, fs1_vals, width, label='false_sharing (adjacent)', color='#C44E52')
bars2 = ax2.bar(x2 + width/2, fs2_vals, width, label='false_sharing_2 (padded)', color='#55A868')

ax2.set_ylabel('Count')
ax2.set_title('L1 Data Cache Misses (6 threads, same socket)')
ax2.set_xticks(x2)
ax2.set_xticklabels(cache_labels)
ax2.legend()
ax2.set_yscale('log')

plt.tight_layout()
plt.savefig('/scratch/cb761055/parallele_programmierung/03/plot_cache_misses.pdf')
