# Iteration 124 report (2026-12-07): how special is the content of the Standard Model

Plan: [`iter-124.md`](iter-124.md), committed before the enumeration (commits c278227 and 7bbc035; the second revised the control K3 before the run). Script and output: `experiments/2026-12-07-iter124/content124.py`, `output-content124.txt`. Probes 159 (prior art) and 160 (the enumeration). Exact enumeration, mathematics; no finding.

**Prior art first (probe 159).** Counting anomaly-free chiral sets is known work (Batra, Dobrescu and Spivak and Cebola et al. read in full, Allanach et al. in full; of Minahan, Ramond and Warner only the abstract was read, and Geng and Marshak's preprint was read in full later, in iteration 129; see [`prior-art.md`](../prior-art.md)). This is a recomputation; nothing here is claimed as new.

## Space (as registered)

Left-handed multiplets of SU(3) x SU(2) x U(1) with colour 1, 3 or 3bar, SU(2) dimension 1 or 2, hypercharge k/6 with |k| <= 12; sets of n = 3 to 6 multiplets; unit of the result: a primitive set (gcd of the k equal to 1) up to permutation and the overall sign of y. Dropped: sets with a field and its conjugate partner, a neutral colour-singlet singlet, all k zero. Imposed: all five local anomaly equations and the global SU(2) condition.

## Controls

K1 met: the observed generation (k = 1, -4, 2, -3, 6) appears at n = 5, every fermion gets a Yukawa term for h = 3 (the Higgs hypercharge 1/2), and the number of accidental U(1) beyond hypercharge is 2 (baryon and lepton number). K2 met: a vector-like pair planted into the observed set is rejected; a set with an odd number of doublets is rejected; the observed row solves the anomaly equations and the row with one k shifted does not. K3 met: the members a = 1/2 and a = 1 of the family of the erratum of iteration 115 appear at n = 6; a = -1/2 (its e^c and nu^c form a vector-like pair) and a = -1 (e^c at k = 0) are rejected, as registered. K4 met: a brute force over all ordered 5-tuples of the observed skeleton and the enumerator give the same 4 sets. K5: printed (all sets for n = 4 and n = 5 are in the output).

**Two mistakes in my script found while reading the first output, before any interpretation** (the first run is overwritten; the numbers of sets were not affected): the control K2c compared rows in the wrong column order and the summary line "controls: all met" did not include K2, so it was stronger than the facts; and the charges of C.2.6 were computed without fixing the sign of y by the Yukawa pattern (the observed set then gave a neutral proton and a charged neutron, an absurd result that exposed the omission). Both are fixed; the output file is from the fixed script.

## Counts

| n | primitive chiral anomaly-free sets | with a doublet Higgs that gives every fermion a mass (C.2.2) | of those, accidental U(1) beyond hypercharge = 2 (C.2.3) | fit SU(5) 10 + 5bar (C.2.4, proxy) |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 |
| 4 | 186 | 0 | 0 | 0 |
| 5 | 4 | 2 | 2 | 1 |
| 6 | 2282 | 302 | 296 | 0 |

Post hoc (not gated), up to the exchange of 3 and 3bar as well: n = 4: 93 sets; n = 5: 3 sets, **1 with C.2.2**; n = 6: 1148 sets, 151 with C.2.2. The two sets at n = 5 with C.2.2 are the observed generation and its colour-conjugate copy; the other two sets at n = 5 are five charged colour-singlet singlets with no Higgs coupling at all.

## Reading, with the rule written before the run

- **(a) holds at the smallest size.** No set with 3 or 4 multiplets has C.2.2, and at n = 5 the observed generation is the only set (up to 3 <-> 3bar) with C.2.2. This is the known statement that the minimal chiral set of this kind is a Standard Model generation. It follows from the size of the space (there is nothing smaller), so it says the generation is *minimal*, not that it is *selected*.
- **(b) holds beyond it.** At n = 6, 151 sets (up to 3 <-> 3bar) share C.2.2 and nearly all (296 of 302) share C.2.3 = 2, so neither property singles out the observed content. Their charges are mostly not those of any known matter (for example four colour triplets with hypercharge 0 and two anti-triplet doublets).
- **C.2.4 is a weak proxy.** Only the observed set fits SU(5) 10 + 5bar; sets with an extra singlet cannot (the sterile singlet at k = 0 was removed by rule). Other simple groups were not tested.
- **C.2.6 (hydrogen and deuterium).** Among the sets with the Standard Model skeleton and C.2.2 (14 sets, 27 pairs of set and sign of y that match the Yukawa pattern of the erratum): hydrogen is neutral in **all 27**, as the SU(2)^2 U(1) condition forces; the neutron is neutral in **1** (the observed set: q_p = 1, q_n = 0, q_e = -1, q_H = 0, q_D = 0). In the other 26 the neutron carries charge (examples: 1/3 and -2/3 quark charges with q_n = -2/3, members of the B - L family with q_n = a). So the control cases of the erratum are reproduced inside this space: neutral hydrogen is a consequence of the anomaly equations; a neutral neutron and a neutral deuteron are not. Caveat: the rule that removes a neutral colour-singlet singlet removes the member a = 0 of the family with a right-handed neutrino, which is the observed physics with a sterile field added, so the statement "only one" is a statement about this grid and rule.

## Generations

The unit is one family. With g identical families the global SU(2) condition becomes g (N_c + 1) even, so even g allows every N_c (arithmetic, not enumerated); the enumeration does not fix g, and the anomaly conditions are the same for every generation.

## Limits

The space (denominator 6, |y| <= 2, colour 1/3/3bar, doublets only, n <= 6) decides every count; counts are not probabilities. Larger representations (Cebola et al. search to SU(3) dimension 10) and sets with n >= 7 are outside. C.2.2 allows one scalar doublet and no scalar singlets, so Majorana masses of singlets are not considered. The SU(5) check is a proxy. Three papers were read (no counts by size in this space are given in them), so agreement of the counts with the literature is unchecked.
