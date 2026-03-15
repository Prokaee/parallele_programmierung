#!/bin/bash
#SBATCH --job-name=omp_exercise      # Name of the job
#SBATCH --output=omp__opt_results.txt     # Where to save the terminal output
#SBATCH --nodes=1                    # Request 1 node
#SBATCH --ntasks=1                   # Request 1 task (process)
#SBATCH --cpus-per-task=12           # Request 12 cores for OpenMP
#SBATCH --time=00:15:00              # Max execution time (15 mins is plenty)

# 1. Compile the source codes
echo "Compiling optimized codes..."
gcc -fopenmp -O3 -march=native slow.c -o slow
gcc -fopenmp -O3 -march=native medium.c -o medium
gcc -fopenmp -O3 -march=native fast.c -o fast

echo "Compilation finished. Starting benchmarks..."
echo ""

# 2. Loop through each program and run it with 1 to 12 threads
for prog in slow medium fast; do
    echo "========== Running $prog =========="
    for t in {1..12}; do
        export OMP_NUM_THREADS=$t
        # Using printf to make the output look clean in the text file
        printf "Threads: %2d | Time: " $t
        ./$prog
    done
    echo ""
done

echo "Benchmark complete!"