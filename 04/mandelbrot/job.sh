#!/bin/bash

#SBATCH --partition=lva
#SBATCH --job-name mandelbrot_pthread
#SBATCH --output=output.log
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=12

make clean && make

echo "=== Mandelbrot pthread benchmark ==="
for t in 1 2 4 8 12; do
    for run in 1 2 3; do
        ./mandelbrot $t
    done
done
