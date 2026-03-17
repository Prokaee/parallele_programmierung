#!/bin/bash
#SBATCH --job-name=false_sharing
#SBATCH --output=false_sharing_results.txt
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=12
#SBATCH --time=00:05:00
#SBATCH --partition=lva

module load gcc/12.2.0-gcc-8.5.0-p4pe45v

cd /scratch/cb761055/parallele_programmierung/03/false_sharing
make clean && make

echo "=== Same socket (cores 0-5) ==="
echo "--- false_sharing ---"
for i in 1 2 3; do
    OMP_NUM_THREADS=6 GOMP_CPU_AFFINITY=0,1,2,3,4,5 ./false_sharing 100000000
done
echo "--- false_sharing_2 ---"
for i in 1 2 3; do
    OMP_NUM_THREADS=6 GOMP_CPU_AFFINITY=0,1,2,3,4,5 ./false_sharing_2 100000000
done

echo ""
echo "=== Cross socket (cores 0,1,2 + 6,7,8) ==="
echo "--- false_sharing ---"
for i in 1 2 3; do
    OMP_NUM_THREADS=6 GOMP_CPU_AFFINITY=0,1,2,6,7,8 ./false_sharing 100000000
done
echo "--- false_sharing_2 ---"
for i in 1 2 3; do
    OMP_NUM_THREADS=6 GOMP_CPU_AFFINITY=0,1,2,6,7,8 ./false_sharing_2 100000000
done

echo ""
echo "=== perf stat general ==="
echo "--- false_sharing ---"
OMP_NUM_THREADS=6 GOMP_CPU_AFFINITY=0,1,2,3,4,5 perf stat ./false_sharing 100000000 2>&1
echo ""
echo "--- false_sharing_2 ---"
OMP_NUM_THREADS=6 GOMP_CPU_AFFINITY=0,1,2,3,4,5 perf stat ./false_sharing_2 100000000 2>&1

echo ""
echo "=== perf cache events ==="
echo "--- false_sharing ---"
OMP_NUM_THREADS=6 GOMP_CPU_AFFINITY=0,1,2,3,4,5 perf stat -e L1-dcache-load-misses -e L1-dcache-store-misses -e LLC-load-misses -e LLC-store-misses ./false_sharing 100000000 2>&1
echo ""
echo "--- false_sharing_2 ---"
OMP_NUM_THREADS=6 GOMP_CPU_AFFINITY=0,1,2,3,4,5 perf stat -e L1-dcache-load-misses -e L1-dcache-store-misses -e LLC-load-misses -e LLC-store-misses ./false_sharing_2 100000000 2>&1
