# Logic Control Bus $\(C_{\text{bank},1}\)$ — Charge and Discharge Simulation

This component implements the analytical modeling and transient circuit simulation for the **12 V / 9 V logic control capacitor bank $\(C_{\text{bank},1}\)$** operating within an ultra-high vacuum (UHV) instrumentation system. It evaluates rectified RC charging dynamics, Zener voltage clamping, and exponential discharge behavior during active Kirchhoff bridge switching.

## 📊 Visual Output

The script renders a two-panel analytical figure evaluating both operational phases:
* **Charging Phase $\(R_{\text{lim}} = 47\,\text{k}\Omega\), \(\tau = 10.34\,\text{s}\)$:** Tracks the terminal voltage across the $220\,\mu\text{F}$ capacitor bank over a $15 \text{s}$ window, highlighting the $12.0\,\text{V}$ Zener diode clamping threshold and the exact regulation time $\(t \approx 7.34\,\text{s}\)$.
* **Discharge Phase in Kirchhoff Bridge (\(\tau_{\text{disch}} \approx 11.95\,\text{ms}\)):** Evaluates the exponential voltage decay over a \(40\,\text{ms}\) actuation window under an active load current of \(I_1 \approx 165.7\,\text{mA}\), comparing the capacitor rail against the \(9.0\,\text{V}\) DC-DC B1209S converter regulation floor.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Computes rectified charging voltage via $`\[V(t) = V_{\text{eff}}(1 - e^{-t/\tau})\) with \(V_{\text{eff}} = V_{\text{peak}} - 2V_d = 23.6\,\text{V}\]`$, and models bridge discharge using an equivalent load resistance $\(R_{\text{eq}} = 9.0\,\text{V} / 0.16569\,\text{A} \approx 54.32\,\Omega\)$.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Generates high-resolution (`300 dpi`) dual-panel comparative plots for hardware timing verification and Appendix S.V.D documentation.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
   ```bash
   pip install numpy matplotlib
   ```

2. Run the computational script:
   ```bash
   python logic_bus_capacitor_charge_discharge.py
   ```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
