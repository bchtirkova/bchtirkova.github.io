---
title: "Transient climate response"
order: 1
publications: "sensitivity"
---

{% capture text %}
The problem of climate change can be modelled mathematically as the radiative response to a perturbed energy input. The perturbation of the energy input is referred to as forcing $$(F [\mathrm{Wm}^{-2}])$$ and the system response can be described by a change in the surface temperature $$(T_s [\mathrm{K}])$$ and a corresponding change in the emission to space $$(\lambda T_s [\mathrm{Wm}^{-2}])$$. In steady state, the flux perturbation is balanced by the change in surface temperature needed to reach the new flux equilibrium: $$F - \lambda T_s = 0$$.

The climate feedback parameter $$\lambda [\mathrm{Wm}^{-2}\mathrm{K}^{-1}]$$ is comprised of a change in the Planck emissivity, increased water vapour content, etc. It is assumed constant and the temperature response to forcing is assumed linear for the small ranges of interest. An Earth's atmosphere representative value is $$\lambda = 1 \mathrm{Wm}^{-2}\mathrm{K}^{-1}$$. A doubling of carbon dioxide concentrations amounts to a forcing of around $$F = 4 \mathrm{Wm}^{-2}$$.
{% endcapture %}
{% include research-row.html text=text image="/images/analytical.webp" alt="Response of the 1D diffusive model" caption="Response of a one-dimensional diffusive model to linearly increasing forcing: forcing, energy imbalance and surface temperature over time (left) and the temperature anomaly profile with depth (right)." %}

To gain intuition for the temperature change over time, the effective heat capacity of the system needs to be accounted for. A simple model for this is a one-dimensional diffusive domain, in which the heat conductivity coefficient accounts for the ocean processes which mix the warmed waters in the upper layers with those below. "Diffusion" here represents a dynamical response of the ocean to a potential difference governed by temperature. To treat the problem analytically, we assume that mixing is proportional to the temperature difference and that the heat conductivity parameter $$K [\mathrm{Wm}^{-1}\mathrm{K}^{-1}]$$ is constant in depth. Setting the 1D heat equation with an upper Robin and a lower Neumann boundary condition describes the forcing-feedback energy input at the top and ensures energy conservation by no flux leakage at the bottom.

For linearly increasing forcing $$F = at$$, the system has a quasi-steady state solution in which the temperature tendency is constant and so is the energy imbalance. The timescale $$\tau$$ to approach this quasi-steady state is a property of the system (i.e. a function of $$c, K, L$$), and is independent of the forcing rate $$a$$ or total forcing $$at$$. Inserting values representative of Earth's oceans ($$L=2600$$m, $$K=350$$Wm$$^{-1}$$K$$^{-1}$$, $$c=4\times10^6$$Jm$$^{-3}$$K$$^{-1}$$), we obtain $$\tau \approx 990$$ years.

The take-home from solving this problem analytically is that for a linear system with linear forcing, we expect the energy imbalance to grow and the surface temperature to accelerate even after $$\sim 100$$ years of linear forcing, because the timescale to approach quasi-steady state is $$\sim 1000$$ years. A press release for this work has been posted [within the Wolfram Community](https://community.wolfram.com/groups/-/m/t/3716486).
