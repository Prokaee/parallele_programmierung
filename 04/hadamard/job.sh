#!/bin/bash

#SBATCH --partition=lva
#SBATCH --job-name hadamard
#SBATCH --output=output.log
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --time=00:10:00

module load gcc/12.2.0-gcc-8.5.0-p4pe45v
module load valgrind/3.20.0-gcc-12.2.0-s3rohq4

make clean && make

N=4000

echo "=== Timing ==="
for run in 1 2 3; do
    ./hadamard_v1 $N
    ./hadamard_v2 $N
    echo "---"
done

echo ""
echo "=== perf stat general ==="
echo "--- V1 (col-major) ---"
perf stat ./hadamard_v1 $N 2>&1
echo ""
echo "--- V2 (row-major) ---"
perf stat ./hadamard_v2 $N 2>&1

echo ""
echo "=== perf cache events ==="
echo "--- V1 (col-major) ---"
perf stat -e L1-dcache-load-misses -e L1-dcache-store-misses -e LLC-load-misses -e LLC-store-misses ./hadamard_v1 $N 2>&1
echo ""
echo "--- V2 (row-major) ---"
perf stat -e L1-dcache-load-misses -e L1-dcache-store-misses -e LLC-load-misses -e LLC-store-misses ./hadamard_v2 $N 2>&1

echo ""
echo "=== cachegrind ==="
echo "--- V1 (col-major) ---"
valgrind --tool=cachegrind ./hadamard_v1 $N 2>&1
echo ""
echo "--- V2 (row-major) ---"
valgrind --tool=cachegrind ./hadamard_v2 $N 2>&1
