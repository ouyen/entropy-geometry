#!/usr/bin/env bash
set -eu
export OPENBLAS_NUM_THREADS=1
for module in analyze replicate calibration check shear verify_circuits network asymptotic audit noise gravitons
do
    echo "=== $module ==="
    python "$module.py"
done
