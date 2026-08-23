# FPGA-Based Fixed-Point IIR Filter Architecture Study

## Overview

This project implements and evaluates fixed-point second-order IIR filter architectures on a Xilinx Artix-7 FPGA using Verilog HDL, Python, and Vivado.

The study focuses on:

- Floating-point reference modeling
- Q1.15 fixed-point data representation
- Q2.14 filter coefficients
- RTL implementation and functional verification
- Synthesis and post-implementation timing/resource analysis
- Architectural comparison of Direct Form-I (DF-I) and Direct Form-II Transposed (DF-II-T)
- 2-sample unfolding as an architectural optimization experiment
- Frequency-response and accuracy analysis

The main implementation target is the Xilinx `xc7a100tcsg324-1` device with a 10 ns clock constraint (100 MHz target).

---

## Filter Representation

The project uses:

- **Input/output:** signed 16-bit Q1.15
- **Coefficients:** signed Q2.14
- **Clock target:** 100 MHz
- **Target FPGA:** Xilinx Artix-7 `xc7a100tcsg324-1`

The filter is implemented as a second-order IIR system.

---

## Architectures Evaluated

### 1. Direct Form-I (DF-I)

DF-I keeps separate delay elements for the input and output paths.

The design was:

- Simulated against a reference model
- Verified for 1000 input samples
- Synthesized in Vivado
- Implemented and timing analyzed

### 2. Direct Form-II Transposed (DF-II-T)

DF-II-T uses a transposed second-order structure with two internal states.

This architecture was also:

- Floating-point verified
- Fixed-point verified
- RTL verified for 1000 samples
- Synthesized
- Implemented and timing analyzed

DF-II-T produced the best overall hardware result among the main architectures tested.

### 3. 2-Sample Unfolded DF-I

A 2-sample unfolding experiment was developed to study whether processing multiple samples through a transformed state representation could improve hardware performance.

The unfolded version was functionally verified, but the added arithmetic/state hardware did not provide a useful FPGA performance advantage.

### 4. 2-Sample Unfolded DF-II-T

The DF-II-T architecture was transformed using a state-space representation and a 2-sample unfolding.

Floating-point verification showed numerical equivalence:

`Maximum absolute difference = 4.44e-16`

The fixed-point unfolded implementation achieved:

- Maximum error: **4 LSB**
- Maximum error: **0.0001220703**
- MSE: **5.4585e-09**
- RMSE: **0.0000738815**
- SNR: **74.94 dB**

The RTL implementation was then verified for all 1000 samples and synthesized/implemented in Vivado.

---

## Verification

The verified RTL designs produced complete sample-by-sample agreement for the tested 1000-sample vectors.

### Verification status

| Design | RTL verification |
|---|---|
| DF-I | 1000/1000 samples matched |
| DF-II-T | 1000/1000 samples matched |
| Unfolded DF-I | 1000/1000 samples matched |
| Unfolded DF-II-T | 1000/1000 samples matched |

The DF-II-T unfolded state-space transformation was also independently verified in Python before RTL implementation.

---

## FPGA Results

### Post-implementation results

The following values are from implemented-design analysis:

| Architecture | LUT | FF | DSP | BRAM | WNS (ns) | Approx. Fmax (MHz) |
|---|---:|---:|---:|---:|---:|---:|
| DF-I | 0 | 16 | 6 | 0 | 0.069 | 100.69 |
| DF-II-T | 0 | 16 | 5 | 0 | 0.560 | 105.93 |
| Unfolded DF-II-T | 16 | 33 | 12 | 0 | 0.288 | 102.96 |

The Fmax values are calculated from the 10 ns clock constraint using:

`Fmax = 1 / (Clock Period - WNS)`

with the result expressed in MHz.

### Interpretation

DF-II-T is the best-performing architecture in this implementation study:

- Highest post-route Fmax: **105.93 MHz**
- Lowest DSP usage among the compared designs: **5 DSPs**
- Only 16 flip-flops
- No BRAM usage
- Positive timing margin of **0.560 ns**

The unfolded DF-II-T design also meets the 100 MHz target, but it requires significantly more resources:

- 12 DSPs
- 33 flip-flops
- 16 LUTs

and its post-route Fmax is lower than the ordinary DF-II-T.

---

## Frequency Response

The filter frequency response shows the expected low-pass behavior, with approximately 0 dB response near DC followed by increasing attenuation toward the Nyquist frequency.

Generated plot:

`results/plots/frequency_response.png`

---

## Results Plots

The project includes:

- `results/plots/frequency_response.png`
- `results/plots/fmax_comparison.png`
- `results/plots/resource_comparison.png`
- `results/plots/accuracy_comparison.png`
- `results/plots/snr_comparison.png`

---

## Project Structure

```text
iir-filter-project/
│
├── rtl/
│   ├── iir_df1.v
│   ├── iir_df2t.v
│   ├── multiplier.v
│   ├── saturation.v
│   └── top.v
│
├── tb/
│   ├── iir_tb.v
│   ├── iir_df1_unfolded_tb.v
│   └── iir_df2t_pipelined_tb.v
│
├── python/
│   ├── reference_model.py
│   ├── fixed_point.py
│   ├── verification.py
│   ├── frequency_response.py
│   ├── plot_results.py
│   └── accuracy_plot.py
│
├── synthesis/
│   └── vivado_reports/
│
├── results/
│   ├── waveforms/
│   ├── plots/
│   └── comparison.csv
│
└── README.md
```

> `multiplier.v`, `saturation.v`, and `top.v` are part of the planned modular project organization and should only be included in the final RTL tree once their implementations are added and verified.

---

## Tools

- Verilog HDL
- Xilinx Vivado 2025.1
- Python 3
- NumPy
- SciPy
- Matplotlib

---

## Final Conclusion

The study shows that the **DF-II Transposed architecture provides the best hardware trade-off for the selected FPGA target**.

It achieves approximately:

- **105.93 MHz post-implementation Fmax**
- **5 DSP48E1 blocks**
- **16 flip-flops**
- **0 BRAM**
- **0 failing endpoints**
- **+0.560 ns WNS**

The 2-sample unfolded DF-II-T architecture was successfully derived, numerically verified, implemented, and measured. However, its additional hardware cost did not produce a higher final operating frequency.

Therefore, **DF-II-T is selected as the preferred architecture for the final implementation**.
