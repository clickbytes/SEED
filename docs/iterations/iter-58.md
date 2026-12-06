# Iteration 58 plan (2026-12-06): limits between theories

Layer 3, first step: **parent laws by limits of constants.** Known physics relates laws by limits of fundamental constants (c to infinity gives Newton from Einstein; h to 0 gives classical from quantum). Mechanical test of whether that structure is present in the corpus, with a control. Written before the run.

**Procedure:** for every formula B of the 120 and every constant z it contains (c, h, hbar, kb, epsilon, G), take lim z -> oo and lim z -> 0 (sympy, z positive). If the limit is a non-trivial expression (not 0, oo or a number) whose **shape** (all variables replaced by one placeholder, numbers kept; at least 5 nodes) equals the shape of some *other* formula A of the 120, record (B, z, direction, A) as a limit-parent link.

**Control:** the same procedure with z drawn at random among the *non-constant variables* of B (the same number of limits per formula, same directions).

**Gate:** the number of limit-parent links from constants exceeds the number from random variables, and exceeds the 97.5th percentile over 20 repetitions of the random-variable control. Report the links found, each with the physics it corresponds to or marked unexplained. Limits that fail to evaluate in sympy are counted and reported.
