# Assignment 1 Report

## Exercise 1: SLURM Job Submission

### Job Submission, State Checking, and Cancellation

SLURM provides three essential commands for job management:

- `sbatch <script>` — submits a batch job defined in a shell script. Returns a job ID.
- `squeue` (or `squ` on LCC3) — shows the state of queued and running jobs (job ID, partition, status, node, etc.).
- `scancel <job_id>` — cancels a running or queued job.

For interactive experimentation, `srun --pty bash` can be used to get a shell on a compute node.

### Submission Script

See [job.sh](job.sh). It submits `/bin/hostname` to print the name of the compute node the job runs on.

```bash
#!/bin/bash
#SBATCH --partition=lva
#SBATCH --job-name jobname_test
#SBATCH --output=output.log
#SBATCH --ntasks=1
#SBATCH --ntasks-per-node=1
#SBATCH --exclusive

/bin/hostname
```

Usage:
```
sbatch job.sh     # submit
squ               # check status
scancel <job_id>  # cancel if needed
```

### 5 Most Important SLURM Parameters

| Parameter | Description | Possible Values | Effect |
|-----------|------------|-----------------|--------|
| `--partition` | Selects which job queue to use | `lva`, `default`, etc. | Determines which set of nodes the job can run on. For this course we use `lva`. |
| `--job-name` | Assigns a human-readable name | Any string | Makes it easier to identify jobs in `squeue` output. |
| `--output` | Redirects stdout to a file | File path (e.g., `output.log`) | Without this, output is lost or sent to a default `slurm-<jobid>.out` file. |
| `--ntasks` | Number of parallel tasks (processes) | Integer >= 1 | Controls how many processes SLURM launches. For MPI programs, this sets the number of MPI ranks. |
| `--exclusive` | Reserves the entire node | Flag (no value) | Ensures no other jobs share the node. Essential for reliable benchmarking since other jobs would interfere with measurements. |

### Running a Program in Parallel

To run a program in parallel on LCC3:

1. **Load a modern compiler** that supports OpenMP:
   ```
   module load gcc/12.2.0-gcc-8.5.0-p4pe45v
   ```
2. **Compile with OpenMP support**:
   ```
   gcc -fopenmp -o my_program my_program.c
   ```
3. **Set the number of threads** via environment variable in the job script:
   ```bash
   export OMP_NUM_THREADS=12
   ./my_program
   ```
4. **Use `--cpus-per-task`** in the SLURM script to request enough cores:
   ```
   #SBATCH --cpus-per-task=12
   ```

For MPI-based parallelism, `--ntasks` controls the number of processes and `mpirun` or `srun` launches them.

---

## Exercise 2: Hardware Characterization (hwloc)

### lstopo Output

Commands run on LCC3:
```
module load hwloc
lstopo --of ascii
```

Output:

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ Machine (62GB total)                                                                                                                                                                                     │
│                                                                                                                                                                                                          │
│ ┌───────────────────────────────────────────────────────────────┐  ┌───────────────────────────────────────────────────────────────┐  ├┤╶─┬─────┼┤╶─┬─────┬──────────────┐                               │
│ │ Package L#0                                                   │  │ Package L#1                                                   │      │1.0      │1.0  │ PCI 0b:00.0  │                               │
│ │                                                               │  │                                                               │      │         │     │              │                               │
│ │ ┌───────────────────────────────────────────────────────────┐ │  │ ┌───────────────────────────────────────────────────────────┐ │      │         │     │ ┌──────────┐ │                               │
│ │ │ NUMANode L#0 P#0 (31GB)                                   │ │  │ │ NUMANode L#1 P#1 (31GB)                                   │ │      │         │     │ │ Net eno1 │ │                               │
│ │ └───────────────────────────────────────────────────────────┘ │  │ └───────────────────────────────────────────────────────────┘ │      │         │     │ └──────────┘ │                               │
│ │                                                               │  │                                                               │      │         │     └──────────────┘                               │
│ │ ┌───────────────────────────────────────────────────────────┐ │  │ ┌───────────────────────────────────────────────────────────┐ │      │         │                                                    │
│ │ │ L3 (12MB)                                                 │ │  │ │ L3 (12MB)                                                 │ │      │         └─────┬──────────────┐                               │
│ │ └───────────────────────────────────────────────────────────┘ │  │ └───────────────────────────────────────────────────────────┘ │      │          1.0  │ PCI 0b:00.1  │                               │
│ │                                                               │  │                                                               │      │               │              │                               │
│ │ ┌─────────────┐  ┌─────────────┐              ┌─────────────┐ │  │ ┌─────────────┐  ┌─────────────┐              ┌─────────────┐ │      │               │ ┌──────────┐ │                               │
│ │ │ L2 (256KB)  │  │ L2 (256KB)  │  ├┤  ├┤  ├┤  │ L2 (256KB)  │ │  │ │ L2 (256KB)  │  │ L2 (256KB)  │  ├┤  ├┤  ├┤  │ L2 (256KB)  │ │      │               │ │ Net eno2 │ │                               │
│ │ └─────────────┘  └─────────────┘              └─────────────┘ │  │ └─────────────┘  └─────────────┘              └─────────────┘ │      │               │ └──────────┘ │                               │
│ │                                    6x total                   │  │                                    6x total                   │      │               └──────────────┘                               │
│ │ ┌─────────────┐  ┌─────────────┐              ┌─────────────┐ │  │ ┌─────────────┐  ┌─────────────┐              ┌─────────────┐ │      │                                                              │
│ │ │ L1d (32KB)  │  │ L1d (32KB)  │              │ L1d (32KB)  │ │  │ │ L1d (32KB)  │  │ L1d (32KB)  │              │ L1d (32KB)  │ │      ├─────┼┤╶───────┬───────────────┐                              │
│ │ └─────────────┘  └─────────────┘              └─────────────┘ │  │ └─────────────┘  └─────────────┘              └─────────────┘ │      │1.0       1.0  │ PCI 10:00.0   │                              │
│ │                                                               │  │                                                               │      │               │               │                              │
│ │ ┌─────────────┐  ┌─────────────┐              ┌─────────────┐ │  │ ┌─────────────┐  ┌─────────────┐              ┌─────────────┐ │      │               │ ┌───────────┐ │                              │
│ │ │ L1i (32KB)  │  │ L1i (32KB)  │              │ L1i (32KB)  │ │  │ │ L1i (32KB)  │  │ L1i (32KB)  │              │ L1i (32KB)  │ │      │               │ │ Block sda │ │                              │
│ │ └─────────────┘  └─────────────┘              └─────────────┘ │  │ └─────────────┘  └─────────────┘              └─────────────┘ │      │               │ │           │ │                              │
│ │                                                               │  │                                                               │      │               │ │ 135 GB    │ │                              │
│ │ ┌─────────────┐  ┌─────────────┐              ┌─────────────┐ │  │ ┌─────────────┐  ┌─────────────┐              ┌─────────────┐ │      │               │ └───────────┘ │                              │
│ │ │ Core L#0    │  │ Core L#1    │              │ Core L#5    │ │  │ │ Core L#6    │  │ Core L#7    │              │ Core L#11   │ │      │               └───────────────┘                              │
│ │ │             │  │             │              │             │ │  │ │             │  │             │              │             │ │      │                                                              │
│ │ │ ┌─────────┐ │  │ ┌─────────┐ │              │ ┌─────────┐ │ │  │ │ ┌─────────┐ │  │ ┌─────────┐ │              │ ┌─────────┐ │ │      ├─────┼┤╶───────┼┤╶─┬─────┼┤╶───────┬────────────────────────┐ │
│ │ │ │ PU L#0  │ │  │ │ PU L#2  │ │              │ │ PU L#10 │ │ │  │ │ │ PU L#12 │ │  │ │ PU L#14 │ │              │ │ PU L#22 │ │ │      │9.8       9.8      │4.9       4.9  │ PCI 17:00.0            │ │
│ │ │ │         │ │  │ │         │ │              │ │         │ │ │  │ │ │         │ │  │ │         │ │              │ │         │ │ │      │                   │               │                        │ │
│ │ │ │   P#0   │ │  │ │   P#1   │ │              │ │   P#5   │ │ │  │ │ │   P#6   │ │  │ │   P#7   │ │              │ │  P#11   │ │ │      │                   │               │ ┌─────────┐            │ │
│ │ │ └─────────┘ │  │ └─────────┘ │              │ └─────────┘ │ │  │ │ └─────────┘ │  │ └─────────┘ │              │ └─────────┘ │ │      │                   │               │ │ Net ib0 │            │ │
│ │ │ ┌─────────┐ │  │ ┌─────────┐ │              │ ┌─────────┐ │ │  │ │ ┌─────────┐ │  │ ┌─────────┐ │              │ ┌─────────┐ │ │      │                   │               │ └─────────┘            │ │
│ │ │ │ PU L#1  │ │  │ │ PU L#3  │ │              │ │ PU L#11 │ │ │  │ │ │ PU L#13 │ │  │ │ PU L#15 │ │              │ │ PU L#23 │ │ │      │                   │               │                        │ │
│ │ │ │         │ │  │ │         │ │              │ │         │ │ │  │ │ │         │ │  │ │         │ │              │ │         │ │ │      │                   │               │ ┌────────────────────┐ │ │
│ │ │ │  P#12   │ │  │ │  P#13   │ │              │ │  P#17   │ │ │  │ │ │  P#18   │ │  │ │  P#19   │ │              │ │  P#23   │ │ │      │                   │               │ │ OpenFabrics mlx4_0 │ │ │
│ │ │ └─────────┘ │  │ └─────────┘ │              │ └─────────┘ │ │  │ │ └─────────┘ │  │ └─────────┘ │              │ └─────────┘ │ │      │                   │               │ └────────────────────┘ │ │
│ │ └─────────────┘  └─────────────┘              └─────────────┘ │  │ └─────────────┘  └─────────────┘              └─────────────┘ │      │                   │               └────────────────────────┘ │
│ └───────────────────────────────────────────────────────────────┘  └───────────────────────────────────────────────────────────────┘      │                   │                                          │
│                                                                                                                                           │                   └─────┼┤╶─┬─────┬───────────────────┐      │
│                                                                                                                                           │                    4.9      │4.9  │ PCI 19:00.0       │      │
│                                                                                                                                           │                             │     │                   │      │
│                                                                                                                                           │                             │     │ ┌───────────────┐ │      │
│                                                                                                                                           │                             │     │ │ Net enp25s0f0 │ │      │
│                                                                                                                                           │                             │     │ └───────────────┘ │      │
│                                                                                                                                           │                             │     └───────────────────┘      │
│                                                                                                                                           │                             │                                │
│                                                                                                                                           │                             └─────┬───────────────────┐      │
│                                                                                                                                           │                              4.9  │ PCI 19:00.1       │      │
│                                                                                                                                           │                                   │                   │      │
│                                                                                                                                           │                                   │ ┌───────────────┐ │      │
│                                                                                                                                           │                                   │ │ Net enp25s0f1 │ │      │
│                                                                                                                                           │                                   │ └───────────────┘ │      │
│                                                                                                                                           │                                   └───────────────────┘      │
│                                                                                                                                           │                                                              │
│                                                                                                                                           ├─────┼┤╶───────┼┤╶───────┬─────────────┐                      │
│                                                                                                                                           │0.2       0.2            │ PCI 07:00.0 │                      │
│                                                                                                                                           │                         └─────────────┘                      │
│                                                                                                                                           │                                                              │
│                                                                                                                                           └─────┬─────────────┐                                          │
│                                                                                                                                                 │ PCI 00:1f.2 │                                          │
│                                                                                                                                                 └─────────────┘                                          │
└──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ Host: login.lcc3.uibk.ac.at                                                                                                                                                                              │
│                                                                                                                                                                                                          │
│ Date: Tue 03 Mar 2026 01:40:37 PM CET                                                                                                                                                                    │
└──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### Hardware Information from lstopo

#### CPUs and Cores

Each LCC3 compute node has **2 physical CPUs** (sockets), each being an **Intel Xeon X5650** with **6 cores**. This gives a total of **12 physical cores** per node. With Hyper-Threading enabled, each core provides 2 hardware threads, resulting in **24 logical processors** (PUs in lstopo).

#### Memory Hierarchy

**RAM**: The node has **62 GB of total RAM** (as reported by lstopo), split across 2 NUMA nodes (~31 GB each). The official LCC3 documentation states 48 GB per node — the difference is likely due to the login node having more RAM, or the way the OS reports usable memory.

**NUMANode**: NUMA stands for Non-Uniform Memory Access. There are **two NUMANodes** because each of the two CPU sockets has its own integrated memory controller with its own set of RAM. Accessing memory attached to the local socket is faster than accessing memory on the remote socket (which must go through the QPI interconnect). lstopo shows this as `NUMANode P#0` and `NUMANode P#1`.

**Caches**:

| Cache Level | Size | Scope | Notes |
|------------|------|-------|-------|
| L1d (data) | 32 KB | Per core | Fastest cache, stores frequently used data |
| L1i (instruction) | 32 KB | Per core | Stores frequently used instructions |
| L2 | 256 KB | Per core | Unified cache, per-core |
| L3 | 12 MB | Per socket (shared by 6 cores) | "Intel Smart Cache", shared among all cores on one socket |

#### Other Observations

- Each core shows 2 PUs (Processing Units), confirming Hyper-Threading is active (e.g., Core L#0 has PU P#0 and PU P#12).
- The output shows various I/O devices: network interfaces (`eno1`, `eno2`, `enp25s0f0`, `enp25s0f1`), an InfiniBand adapter (`ib0` / `mlx4_0`) for high-speed inter-node communication, and a 135 GB local disk (`sda`).
- The QPI (QuickPath Interconnect) links between the two sockets run at 6.4 GT/s, enabling cross-socket communication.

### Maximum Threads for Parallelization

With 2 sockets x 6 cores x 2 threads (Hyper-Threading) = **24 threads maximum**.

In practice, for compute-bound workloads, using **12 threads** (one per physical core) often gives better performance than using all 24 Hyper-Threads, since Hyper-Threading shares execution resources within a core.

### Comparison with CPU Documentation

| Property | Intel Documentation | lstopo Observation |
|----------|-------------------|--------------------|
| Cores per CPU | 6 | 6 per socket |
| Threads per CPU | 12 | 12 PUs per socket (6 cores x 2) |
| Number of sockets | — | 2 (dual-socket system) |
| Total cores | — | 12 |
| Total threads | — | 24 |
| L3 Cache | 12 MB (Smart Cache) | 12 MB per socket |
| Base frequency | 2.66 GHz | — (not shown by lstopo) |
| Max turbo frequency | 3.06 GHz | — (not shown by lstopo) |
| RAM | Max 288 GB (DDR3) | 62 GB reported by lstopo (login node) |
| Memory channels | 3 per CPU | — (not directly shown) |

The lstopo output matches the Intel documentation. Each socket shows 6 cores with 2 PUs each and 12 MB L3 cache, consistent with the X5650 specs. The only difference is the reported RAM (62 GB vs. documented 48 GB for compute nodes), as this output was taken from the login node which may have a different memory configuration.
