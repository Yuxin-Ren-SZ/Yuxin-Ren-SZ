<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Yuxin-Ren-SZ/Yuxin-Ren-SZ/main/assets/banner-dark.png">
  <img alt="Spike raster and LFP from an HD-MEA recording" src="https://raw.githubusercontent.com/Yuxin-Ren-SZ/Yuxin-Ren-SZ/main/assets/banner-light.png" width="100%">
</picture>

# Yuxin Ren

**Neural population dynamics · BCI · closed-loop neural decoding**

MS Artificial Intelligence Engineering – Biomedical Engineering (Research) @ Carnegie Mellon University

✉️ [yuxinren@andrew.cmu.edu](mailto:yuxinren@andrew.cmu.edu)

---

## About

I build computational frameworks for characterizing neural population dynamics — latent variable models of large-scale neural recordings, aimed at brain-computer interfaces and closed-loop neural decoding. In practice that means linear dynamical systems, dimensionality reduction, and signal processing applied to high-density multielectrode array and intracranial EEG data.

Dual background: neurobiology at the bench, computer science in systems and ML. I write the pipeline and I run the culture.

---

## Featured Projects

| [FreezerManager](https://github.com/Yuxin-Ren-SZ/FreezerManager) | [LabTool](https://github.com/Yuxin-Ren-SZ/LabTool) |
|---|---|
| <sub>C++20 · gRPC · PostgreSQL</sub><br><br>A self-hostable, open-core backend for biospecimen &amp; freezer inventory in academic and clinical labs.<br><br>• Append-only hash-chained audit log<br>• Field-level PHI encryption (envelope KMS)<br>• RBAC via PostgreSQL row-level security<br>• Pluggable storage · aliquot lineage · chain of custody<br>• CI-enforced sanitizer builds | <sub>HTML · JavaScript · zero-dependency</sub><br><br>A browser-only toolbox for the calculations a wet lab does every day.<br><br>• BCA assay, qPCR calculator &amp; plotter<br>• Cell seeding, reverse transcription, plate layout<br>• Reads raw instrument output directly<br>• All data stays local — no login, no backend<br>• [Live tool](https://yuxin-ren-sz.github.io/LabTool/) · [Source](https://github.com/Yuxin-Ren-SZ/LabTool) |

| [Yuxin_MEA](https://github.com/Yuxin-Ren-SZ/Yuxin_MEA) |
|---|
| <sub>Python · Kilosort4 · SpikeInterface · Dash</sub><br><br>An end-to-end HD-MEA analysis stack (MaxWell MaxTwo recordings): preprocessing → Kilosort4 spike sorting → metric-threshold auto-curation → network burst detection.<br><br>• ML burst detector: per-unit Poisson HMM + HDBSCAN clustering over a multi-scale feature matrix<br>• Burstlet → network-burst → superburst hierarchy<br>• Interactive Plotly plate viewer + multipage Dash dashboard<br>• ~200-test pytest suite |

**Research computing** — nnU-Net segmentation that cut MRI volumetrics from 2–3 hours to 10–20 minutes.

---

## Research Experience

| Lab | Role | Dates |
|---|---|---|
| Sadegh Lab, UC Davis Health | Junior Specialist | Mar 2024 – Jul 2026 |
| Moxon Lab, UC Davis | Student Assistant IV | Sep 2022 – Jun 2024 |

<details>
<summary><b>Selected Publications &amp; Posters</b></summary>

**Manuscripts in preparation**

- Bacha T., Fan J., **Ren Y.**, Martinez I., Mayrhofer F., McMahon M., Panigrahi A., Hochstetler A., Lehtinen M., Chechneva O., Sadegh C. "Neonatal Piglet Model of Post-Hemorrhagic Hydrocephalus." 2026.
- Bacha T., **Ren Y.**, Fan J., Warner D., Panigrahi A., McMahon M., Hochstetler A., Lehtinen M., Chechneva O., Sadegh C. "Specificity of AAV Delivered via Cerebrospinal Fluid to Human Choroid Plexus." 2026.

**Posters &amp; presentations**

- Cranick M, Chechneva O, **Ren Y**, Bacha T, Panigrahi A, Martinez I, Gann M, Savalia K, Sadegh C. "Oxidized Transthyretin as a Biomarker in the Cerebrospinal Fluid following Traumatic Brain Injury." Submitted poster, AANS, San Antonio, 2026.
- Bacha T, **Ren Y**, McMahon M, Panigrahi A, Warner D, Vijayakartik V, Hochstetler A, Cord BJ, Lehtinen MK, Chechneva O, Sadegh C. "Adeno-associated virus serotype comparison for human choroid plexus transduction using ex vivo tissue specimens." Oral presentation, Society for Neuroscience, San Diego, 2025.
- Li R, **Ren Y**, Castillo J, Le M, Pivetti C, Sutin J, Wang A, Sadegh C. "Concurrent Measurement of Pressure in Brain Compartments." Poster, 4th Annual Research Symposium, Center for Neuroengineering and Medicine, UC Davis, 2025.
- Roadarmel A, Peters L, **Ren Y**, Moxon K. "Linear Decoding of Choice." Poster, 3rd Annual Research Symposium, Center for Neuroengineering and Medicine, UC Davis, 2024.

</details>

---

## Skills

#### Languages

![Python](https://img.shields.io/badge/python-%233670A0.svg?style=for-the-badge&logo=python&logoColor=ffdd54) ![C](https://img.shields.io/badge/c-%2300599C.svg?style=for-the-badge&logo=c&logoColor=white) ![C++](https://img.shields.io/badge/c%2B%2B-%2300599C.svg?style=for-the-badge&logo=cplusplus&logoColor=white) ![R](https://img.shields.io/badge/r-%23276DC3.svg?style=for-the-badge&logo=r&logoColor=white) ![MATLAB](https://img.shields.io/badge/MATLAB-%23E16737.svg?style=for-the-badge) ![Go](https://img.shields.io/badge/go-%2300ADD8.svg?style=for-the-badge&logo=go&logoColor=white) ![Java](https://img.shields.io/badge/java-%23ED8B00.svg?style=for-the-badge&logo=openjdk&logoColor=white) ![Verilog](https://img.shields.io/badge/Verilog-%236C7A89.svg?style=for-the-badge) ![SystemVerilog](https://img.shields.io/badge/SystemVerilog-%236C7A89.svg?style=for-the-badge)

#### Machine Learning & Data

![PyTorch](https://img.shields.io/badge/PyTorch-%23EE4C2C.svg?style=for-the-badge&logo=pytorch&logoColor=white) ![TensorFlow](https://img.shields.io/badge/TensorFlow-%23FF6F00.svg?style=for-the-badge&logo=tensorflow&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white) ![SciPy](https://img.shields.io/badge/SciPy-%230C55A5.svg?style=for-the-badge&logo=scipy&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white) ![Matplotlib](https://img.shields.io/badge/Matplotlib-%2311557c.svg?style=for-the-badge&logo=matplotlib&logoColor=white) ![Seaborn](https://img.shields.io/badge/Seaborn-%234c72b0.svg?style=for-the-badge&logo=seaborn&logoColor=white) ![Plotly](https://img.shields.io/badge/Plotly-%237A76FF.svg?style=for-the-badge&logo=plotly&logoColor=white) ![SpikeInterface](https://img.shields.io/badge/SpikeInterface-%235980A6.svg?style=for-the-badge)

#### Tools & DevOps

![Git](https://img.shields.io/badge/git-%23F05033.svg?style=for-the-badge&logo=git&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-%23FCC624.svg?style=for-the-badge&logo=linux&logoColor=black) ![CMake](https://img.shields.io/badge/CMake-%23008FBA.svg?style=for-the-badge&logo=cmake&logoColor=white) ![Make](https://img.shields.io/badge/Make-%236D6D6D.svg?style=for-the-badge) ![SQLite](https://img.shields.io/badge/sqlite-%2307405e.svg?style=for-the-badge&logo=sqlite&logoColor=white) ![Fiji](https://img.shields.io/badge/Fiji-%2300B4A0.svg?style=for-the-badge) ![LaTeX](https://img.shields.io/badge/latex-%23008080.svg?style=for-the-badge&logo=latex&logoColor=white)

#### Wet Lab

![Primary neuron culture](https://img.shields.io/badge/Primary_neuron_culture-%235980A6.svg?style=for-the-badge) ![IHC / ICC](https://img.shields.io/badge/IHC_%2F_ICC-%235980A6.svg?style=for-the-badge) ![Cryosectioning](https://img.shields.io/badge/Cryosectioning-%235980A6.svg?style=for-the-badge) ![Confocal imaging](https://img.shields.io/badge/Confocal_imaging-%235980A6.svg?style=for-the-badge) ![Rodent surgery](https://img.shields.io/badge/Rodent_surgery-%235980A6.svg?style=for-the-badge) ![qPCR](https://img.shields.io/badge/qPCR-%235980A6.svg?style=for-the-badge)
