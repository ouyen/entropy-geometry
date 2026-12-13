# GHZ State Benchmarking Across Cloud-Based Quantum Processors — Normalized Dataset

Multipartite entanglement benchmark of eight cloud-accessible superconducting
quantum processors, measured by preparing GHZ states of increasing size and
estimating their fidelity.

**24 runs · 201 measurements · 8 backends · 3 providers**

Every measurement in this release is complete: measured values, device
calibration, ideal circuit and the physical qubits it ran on.

Every run is one self-contained JSON file: results, the device calibration at
execution time, the ideal circuit, the circuit as actually executed on hardware,
and an explicit statement of what could *not* be recovered.

---

## What is in here

```
normalized_results/     24 JSON files, one per run
schema/                 ghz_result_v1.schema.json — the data contract
scripts/                the two normalizers that produced the dataset
```

| Provider | Backend | Qubits | Runs | Measurements |
|---|---|---|---|---|
| IBM | ibm_pittsburgh | 156 | 5 | 58 |
| IBM | ibm_basquecountry | 156 | 3 | 55 |
| IBM | ibm_torino | 133 | 4 | 44 |
| IBM | ibm_miami | 120 | 5 | 24 |
| IBM | ibm_phoenix | 120 | 1 | 5 |
| CESGA | qmio | 32 | 4 | 5 |
| AWS / IQM | iqm_emerald | 54 | 1 | 5 |
| AWS / IQM | iqm_garnet | 20 | 1 | 5 |

All devices in this release are superconducting.

A *run* is one benchmarking session on one device at one point in time. A
*measurement* is one GHZ size within a run. Repeated runs on the same device
are deliberate: they show how much the same experiment varies over time.

> **`ibm_torino` is in this dataset but is not analysed in the accompanying
> paper**, which reports nine devices. Its four runs were measured with the
> same protocol as the rest and are included here for completeness.

## Reading a file

```python
import json

run = json.load(open("normalized_results/ibm_torino_20260109_012840.json"))

run["metadata"]      # backend, provider, technology, timestamp, source files
run["protocol"]      # method, fidelity formula, epsilon, delta, qubit range
run["results"]       # one entry per GHZ size
run["calibration"]   # T1, T2, readout error for every qubit of the device
run["limitations"]   # what is not knowable about this run, stated explicitly
```

Validate against the schema before relying on any field:

```python
from jsonschema import Draft202012Validator
schema = json.load(open("schema/ghz_result_v1.schema.json"))
Draft202012Validator(schema).validate(run)
```

## Two things to get right before using the data

**1. `fidelity` is not the state fidelity.**

For runs using the `witnesses` method, `fidelity` holds **μ̂**, the QuSquare
estimator averaged over the 2^N−1 non-identity stabilizers. It can go negative
under heavy noise. The GHZ state fidelity is in **`ghz_fidelity`**, derived as

```
F = (1 + (2^N − 1) · μ̂) / 2^N
```

For `population_coherence` runs both fields are equal, because (P+C)/2 is
already the state fidelity. **Use `ghz_fidelity` for anything physical.**

**2. Check `limitations.observables_alignment` before pairing arrays.**

In most runs `observables[i]` corresponds to `expected_values[i]`. In one early
run it does not: `observables` holds the full sampling pool while
`expected_values` holds only the measured subset. The field says so per run.

## How the GHZ states were built

Two constructions appear, and `circuit_mode` records which was used:

- **`center_out`** — Hadamard on the middle qubit, then CNOTs expanding to both
  sides. Two-qubit depth N/2 instead of N−1. Used on every device here.
- **`binary_tree`** — logarithmic depth, possible only with all-to-all
  connectivity. Not used by any device in this release.

Both the ideal circuit (`circuit_qasm`, logical qubits) and the executed one
(`transpiled_circuit_qasm`, physical qubits and the device's native gate set)
are embedded per measurement, together with the logical→physical mapping in
`physical_qubits`.

> **Qubit numbering is not uniform across vendors.** IQM numbers its qubits
> from 1; IBM and CESGA number from 0. Do not assume a base when joining
> `physical_qubits` against `calibration.qubit_properties[].number` — use the
> numbers as given, within the same run.

## Scope and known limitations

- **Every measurement here is complete.** All 201 have measured values, device
  calibration, the ideal circuit and the physical qubits used.
- **Two devices benchmarked in the accompanying paper are not in this release**:
  Rigetti Cepheus-1 and AQT IBEX-Q1, both reached through Amazon Braket. Braket
  returned `"Not available in program_set"` instead of the compiled program, so
  the physical qubits those runs used could not be recovered in time. They are
  expected in a later version, which is why this release contains only
  superconducting devices.
- Runs used for commissioning the benchmark are **not** part of this dataset.
  They are documented but excluded, as they were taken while the protocol was
  still being tuned and their results are not comparable.

Each file states its own limitations in the `limitations` block. Nothing is
omitted silently.

## Provenance

Raw experimental data: https://github.com/NQUIRE-Center/Cross-Platform-Benchmarking

The `scripts/` directory contains the two normalizers that turn that raw data
into this dataset, so every value here can be traced back to its source. Each
run also lists its originating raw files in `metadata.original_files`, and the
Braket runs carry their quantum task ARNs in `results[].task_ids`.

## Citation

If you use this dataset, please cite both the dataset DOI and the accompanying
paper (see the record's related identifiers).

## License

CC BY 4.0 — use it, modify it, redistribute it, with attribution.
