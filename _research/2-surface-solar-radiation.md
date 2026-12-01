---
title: "Surface solar radiation"
order: 2
publications: "shortwave"
---

Surface solar radiation, a key energy budget variable, shows pronounced decadal-scale trends, which are often attributed to anthropogenic aerosols. In a series of studies, we investigated how much of these trends can arise from internal variability of the climate system, which climate modes of variability they relate to, and through which physical pathway.

{% capture text %}
We first performed a statistical analysis on unforced multi-century Coupled Model Intercomparison Project Phase 6 (CMIP6) simulations (piControl), which do not include any natural (e.g. volcanoes) or anthropogenic (e.g. greenhouse gases and aerosols) forcing ([Chtirkova et al., 2022](https://doi.org/10.1029/2021JD036332)). We showed that for surface solar radiation the distribution of all possible N-year trends can be analytically derived from the standard deviation of the underlying time series. This results from two important properties of the time series: the distribution of all values is Gaussian and there is no autocorrelation in time. Based on this, we can estimate the probability of an unforced trend (or an unforced component contributing to a trend) for different spots on the planet.
{% endcapture %}
{% include research-row.html text=text image="/images/pub_iv_gaussians.webp" alt="Distribution of unforced trends" caption="Distribution of unforced 10-, 30-, 50- and 100-year trends of surface solar radiation for the grid box containing Lindenberg, Germany, in CMIP6 piControl simulations. At this location, an unforced trend with a magnitude of 2.7 Wm<sup>-2</sup>/decade can be sustained over 30 years with a probability of 10% (90th percentile of the 30-year trend distribution). The magnitude of unforced trends decreases over longer time scales." %}

{% capture text %}
To investigate the possible causes of such unforced trends, we started from known climate modes of variability like the El Niño-Southern Oscillation, the Pacific Decadal Oscillation (PDO) and the Atlantic Multidecadal Oscillation, and linked trends in the climate indices to trends in surface solar radiation in the same simulations ([Chtirkova et al., 2023](https://doi.org/10.1029/2023JD038573)). This revealed distinct regional patterns of large-scale variability of radiation related to each climate index. The known historical evolution of the climate indices can then be used to hypothesize on the influence of internal variability versus anthropogenic aerosols on observed decadal trends in different regions.
{% endcapture %}
{% include research-row.html text=text image="/images/pub_iv_pdo.webp" alt="Surface solar radiation trends related to the PDO" caption="Surface solar radiation trend patterns during periods of increasing and decreasing PDO index in CMIP6 piControl simulations." %}

{% capture text %}
Finally, we investigated the physical pathway behind this link ([Chtirkova et al., 2024](https://doi.org/10.1029/2023JD040520)). Motivated by the observed correlation between the PDO index and surface solar radiation trends in Europe and the United States, and the dynamical mechanism for it suggested by [Augustine and Capotondi (2022)](https://doi.org/10.1029/2021JD036342), we used the atmospheric component of the Icosahedral Nonhydrostatic Model (ICON-A) with prescribed sea surface temperatures in the North Pacific corresponding to specific PDO index values. The simulations revealed that such a large-scale perturbation in the sea surface temperatures leads to a **global redistribution of clouds**, which alters surface solar radiation far away from the North Pacific.
{% endcapture %}
{% include research-row.html text=text image="/images/pub_iv_obs.webp" alt="Simulated and observed surface solar radiation trends" caption="Left: surface solar radiation response to a PDO sea surface temperature perturbation in ICON-A. Right: historical evolution of the PDO index and spatially aggregated trends of surface solar radiation in Europe ([Sanchez-Lorenzo et al., 2015](https://doi.org/10.1002/2015JD023321)), the United States ([Augustine and Capotondi, 2022](https://doi.org/10.1029/2021JD036342)) and Nandi, Fiji ([Correa et al., 2024](https://doi.org/10.1029/2024JD041014)). The direction of the trends (positive versus negative) relative to the PDO index corresponds with the prediction from the idealized simulations." %}

A further investigation of the role of radiative anomalies in shaping and sustaining climate modes of variability is needed, e.g. the surface brightening in the warm sector and the surface dimming in the cold sector of the sea surface temperature anomalies.

Beyond trends, persistent periods of extremely high and low surface solar radiation are relevant for photovoltaic power generation and grid planning, which we explored in a related study ([Senger et al., 2024](https://doi.org/10.1029/2023EF004266)).
