#!/bin/bash
#SBATCH --job-name=mandelbrot
#SBATCH --output=mandelbrot_results.txt
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --time=00:05:00
#SBATCH --partition=lva

cd /scratch/cb761055/parallele_programmierung/03/mandelbrot
make clean && make

echo "=== Mandelbrot benchmark (3 runs) ==="
for i in 1 2 3; do
    /usr/bin/time -v ./mandelbrot 2>&1
    echo "---"
done
