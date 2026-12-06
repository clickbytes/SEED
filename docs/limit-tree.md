# Tree of limits between theories (iteration 89; lead 11)

Compiled from the verified limit relations of iterations 59, 60 and 61 (the 3 relations found in unlabelled data, the 2 own-corpus Newton limits, and the planted family corpus of iteration 60). An edge means: the child is the parent with one variable taken to 0 or infinity (exact match). Nothing here is new physics; it is the known structure of "theory A reduces to theory B" in the project's own corpora.

```mermaid
graph TD
  SR[relativistic momentum, kinetic energy, velocity addition, time dilation, length contraction, Doppler] -- c to infinity --> NM[Newtonian momentum, kinetic energy, Galilean addition, absolute time, rigid length, plain frequency]
  GRT[Schwarzschild time dilation] -- c to infinity or G to 0 --> FLAT[flat time]
  RP[retarded potential of a moving charge] -- c to infinity or v to 0 --> CP[Coulomb potential]
  PL[Planck law] -- h to 0 --> RJ[Rayleigh-Jeans]
  QO[quantum oscillator energy] -- h to 0 --> EQ[equipartition kT]
  CM[Compton] -- c to infinity --> TH[Thomson, no recoil]
  FR[Friedmann with curvature] -- k to 0 --> FF[flat Friedmann]
  WG[waveguide wavenumber] -- d to infinity --> FS[free-space wavenumber]
  GA[Gaussian centred at theta1] -- theta1 to 0 --> G0[centred Gaussian]
  VW[van der Waals] -- a to 0 and b to 0 --> IG[ideal gas]
  EMR[energy-momentum relation] -- m to 0 --> MS[massless E = p c]
  KP[Kepler with two masses] -- m2 to 0 --> KT[Kepler, test mass]
```

## Where the tree stops

- The top nodes are special relativity, general relativity, Planck/quantum and electrodynamics. **No node in either corpus has more than one theory as a parent**: there is no formula that reduces to both the relativistic and the quantum branch with a limit. The "missing common parent" of lead 11 is, in this data, simply the absence of a unified formula; the data cannot tell whether one exists.
- The tree is mostly depth 1 (21 planted edges, 3 unplanted in data, 2 in the own corpus); chains exist only in the van der Waals to ideal gas case (two steps).
- Limit constants that carry a branch: `c` (relativity, 9 of the 21 planted edges), `h` (quantum, 2), `G` (1), `k_B` (0), `d` or `a`, `b` (geometry/medium). A limit of `c` goes from the new theory to the old one in mechanics and electromagnetism alike.
