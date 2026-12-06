# Iteration 64 plan (2026-12-06): how much of the shared structure is one family?

F005 rests on 11 pieces; 6 to 8 uses of the Lorentz factor head the dictionary. Question: remove formulas family by family and see what remains. Written before the run.

**Procedure:** on the 100 Feynman formulas, name-based dictionary as in iteration 48 reading (b) (entries of at least 4 nodes), popularity-preserving relabelling null (60 runs per step). Step 0: all formulas. Step k: additionally remove every formula that contains the k-th entry of the full dictionary (in order of its greedy selection), keeping the order of entries fixed from step 0. Report formulas left, bits saved, null mean and interval at each step.

**Gate:** after removing the formulas containing the three largest entries (Lorentz factor, Planck factor, Boltzmann argument), the remaining formulas still save bits above the null's 97.5th percentile. If not, the shared structure of the corpus is carried by those three families.
