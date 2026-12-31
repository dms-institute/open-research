# Can 200 nm optical relays form a metre-scale sensing swarm?

Find a physically consistent design, or identify the first assumption that fails. A result on one link is valuable even if the whole system remains open. Work with synthetic signals, published measurements and simulations. Separate device evidence from assumed functions.

## System requirements

- Each complete bot fits within 200 nm on every axis, including interfaces, coatings and power coupling.
- Bots cooperate over metre-scale spans in three dimensions. Spatial resolution is 5 µm. Population, spacing and coverage density remain open.
- Every bot records membrane voltage simultaneously at 50 µs intervals. Preserve the complete waveform for every node during buffered capture and return it after capture. Word length, allowable voltage error, capture duration and upload deadline remain open.
- An external sender selects recording and bioelectric stimulation targets. The swarm handles intermediate optical relaying in water. The external receiver is the endpoint.
- Optical interactions among the bots provide distributed reservoir computation in 3D.

A [single-nanorod sensor](https://doi.org/10.1021/acsphotonics.8b00206), a [nanoscale light source](https://pmc.ncbi.nlm.nih.gov/articles/PMC5472166/) and a [photothermal actuator](https://pubmed.ncbi.nlm.nih.gov/24975778/) address different parts of the problem. Test whether proposed combinations share compatible wavelengths, geometry, timing and energy budgets.

## SW-1a · Can a pulse survive a chain?

Run `python3 relay.py` in this folder. The example assumes an independent Poisson pulse count, no background and perfect regeneration after any nonempty pulse. Change the hop length while holding span and received counts fixed. Add background counts or a link with lower efficiency.

**Check** Reproduce the ideal case, show the one-hop limit and report both per-bit and whole-capture failure probabilities. Include a case where ignoring background changes the conclusion. State how the gate resets and where pulse energy comes from.

## SW-1b · Can three bots regenerate a signal?

Model two successive optical transfers with the same receiver design. Account for geometric spreading, spectral compatibility, pump leakage, saturation, recovery and heat.

**Check** Show output distributions for empty and occupied time bins at both receivers. A relay that fires on the pump alone fails. Compare the weakest regenerated pulse with the next gate’s threshold and include the whole-device dimensions.

## SW-2a · Can a site distinguish membrane voltage?

Model the potential difference across an identified membrane. Compare two independent synthetic sources separated by 5 µm on each axis. Include common-mode shifts and a simulated stimulation artifact.

**Check** Report voltage reconstruction error, spatial cross-talk and timing skew at 50 µs sampling. Show an unchanged transmembrane voltage when both sides shift equally. State the transducer response time and photon counts used.

## SW-2b · Can the swarm preserve and return every waveform?

Choose a topology, capture length and sample precision. Preload a shared start time, generate different signals per site, buffer them inside the swarm and route them back after capture.

**Check** Reconcile payload with nodes × frames × bits. Report peak local storage, busiest link, latency, retries and missing or reordered words. Inject a dropped block and a clock offset. Explain how the receiver detects each.

## SW-3a · Does the swarm compute across distance?

Feed independent bit streams into opposite regions. Train a linear readout at one end to predict XOR of the local bit and a delayed remote bit. Model the actual path delays and keep the acquisition stream separate.

**Check** Report held-out scores with intact, severed and restored optical links. Compare with a memoryless control. Account for any computation outside the bots and verify waveform recovery during the run.

## SW-3b · Can sensing and stimulation coexist?

Propose a dimensioned layout and a simulated command protocol. Include the power source, memory, relay, sensing surface and stimulation transducer in a single envelope.

**Check** Supply a non-overlap check and simultaneous power and timing budgets. Test an invalid target, a stale command and a neighbouring site in simulation. Identify which performance assumptions lack measurements. No biological intervention is required.
