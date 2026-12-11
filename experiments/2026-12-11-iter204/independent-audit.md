# Independent CP and determinant audit

## Method

`independent_audit.py` reconstructs the flavor matrices from the reported physical inputs and does not call iter200's `held_out` function. It diagonalizes the CSD2 matrix through the Hermitian matrix `M M†`, fixes the Takagi phases from `Uᵀ M U`, and then obtains PMNS. It calculates `J_q` from two distinct CKM quartets and checks equality. It calculates the lepton phase from `J_PMNS` and the PDG modulus expression for `cos δ` using `|Uμ1|`; the latter is independent of the held-out phase formula. It calculates `m_ee` from the Takagi masses and PMNS electron row.

For iterations 196/197's determinant convention, the real heavy-mass sign is `−sign(det(Mu))`. The entire heavy row is multiplied by that sign, keeping `B/M` fixed. The raw determinant before this branch choice is also recorded as a diagnostic.

## Reproduction

From the repository root:

```powershell
rtk proxy python out/seed-flavour-rl/experiments/2026-12-11-iter204/independent_audit.py
```

The full machine-readable checks are written to `audit-results.json` beside this report.

## Results

- Iterations 200 and 201: all checked `δ` values and `m_ee` values reproduce within `1e-8` degrees/meV. The largest unitarity and Takagi off-diagonal residuals are below `2e-15`. Two CKM Jarlskog quartets agree within `1e-14`.
- CP sign convention: when `J_q < 0`, the raw PMNS phase is the reflected branch. The reported phase applies the explicit `sign(J_q)` orientation to `sin δ`, while `cos δ` comes from moduli. With that convention, all reported phases reproduce. For example, iteration 206's components 1 and 2 have raw phases `115.7405°` and `115.0769°`, and oriented phases `244.2595°` and `244.9231°`.
- Iteration 206: the independently recomputed full gates equal the recorded gates (`0.9561473842`, `0.9964530012`, `0.9974111569`). The direct shared gate for component 2 is `0.9973721538`; the held-out `αq` residual is `0.9974111569` and sets the joint gate. Thus the `3.90e-5` difference is the separately applied held-out quark constraint, not a reconstruction discrepancy.
- Iteration 206 determinant: after the real-mass branch sign, all three total determinant arguments are `0°` with positive real determinants. Before that branch sign, component 0 is `180°`; applying its required heavy mass sign `−1` makes it positive, with the corresponding complete heavy-row sign preserving `B/M`.
- Corrected iteration 202: for each component, the minimum-gate eligible endpoint at `eta=0` was independently reconstructed from the saved 198 conditioned geometry into physical inputs, then re-evaluated. Gates reproduce to `<4e-13`, phases to `<6e-13°`, and `m_ee` to `<2e-14 meV`. The result does not call iter200's holdout function.

## Witnesses checked for iteration 206

| Component | Seed | Rank/gate | `δ` | `m_ee` | Heavy mass sign | `arg det` after branch |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 20601 | 0.9561473842 | 245.801078° | 2.501654 meV | −1 | 0° |
| 1 | 20603 | 0.9964530012 | 244.259490° | 2.496207 meV | +1 | 0° |
| 2 | 20602 | 0.9974111569 | 244.923128° | 3.149933 meV | +1 | 0° |

## Corrected iteration 202 eta=0 endpoints

| Component | Seed | Gate | `δ` | `m_ee` | Heavy mass sign | `arg det` after branch |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 20201 | 0.9564787488 | 245.935763° | 2.500789 meV | −1 | 0° |
| 1 | 20203 | 0.9975344866 | 246.492530° | 2.487922 meV | +1 | 0° |
| 2 | 20201 | 0.9979428138 | 244.647530° | 3.141294 meV | +1 | 0° |
