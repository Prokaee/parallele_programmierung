#!/bin/bash

#SBATCH --partition=lva
#SBATCH --job-name jobname_test
#SBATCH --output=output.log
#SBATCH --ntasks=1
#SBATCH --ntasks-per-node=1

/bin/hostname
