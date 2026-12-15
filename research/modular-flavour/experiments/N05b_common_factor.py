"""N05b — one common threshold-type factor f for the three GUT relations (R_b/1, R_s/(1/3), R_d/3 all equal f?) and the threshold-free combinations.
FROZEN SPEC (before running; uses N05 inputs, Model A tan beta=5): quantities x1=R_b/1, x2=R_s*3, x3=R_d/3 with FULL covariance from linear error propagation in log space of the inputs (mb, ms/mb, md/ms, mtau, mmu/mtau, me/mmu independent).
Hypothesis H1: x1=x2=x3=f (one free parameter): chi2 with 2 dof from generalized least squares. Pass: chi2 <= chi2.isf(0.0027, 2)=11.8 (3 sigma). Also two combinations that cancel a common factor: c1=x2/x1 and c2=x3/x2 must be 1 within 3 sigma (c2 = (md/ms)(mmu/me)/9).
Null control: 200000 random log-uniform (factor 3) triples of (x1,x2,x3) with the same covariance structure -> fraction satisfying H1 chi2<=11.8 (look at how informative the test is).
"""
import numpy as np, json
from scipy import stats
mb, sb, ds, mt, mm, em = (0.965, 0.011/0.965), (0.0182, 0.0010/0.0182), (0.0505, 0.0062/0.0505), (1.293, 0.007/1.293), (0.0588, 0.0005/0.0588), (0.00474, 0.00004/0.00474)
names = ["mb", "sb", "ds", "mt", "mm", "em"]; val = np.array([mb[0], sb[0], ds[0], mt[0], mm[0], em[0]]); rel = np.array([mb[1], sb[1], ds[1], mt[1], mm[1], em[1]])
# log x_i = a_i . log inputs + const
A = np.array([[1, 0, 0, -1, 0, 0],            # R_b = mb/mt
              [1, 1, 0, -1, -1, 0],            # R_s = ms/mmu = mb*sb/(mt*mm)
              [1, 1, 1, -1, -1, -1]], float)   # R_d = md/me = mb*sb*ds/(mt*mm*em)
x = np.exp(A@np.log(val))*np.array([1, 3, 1/3]); C = A@np.diag(rel**2)@A.T
L = np.log(x); f_hat = float(np.ones(3)@np.linalg.solve(C, L)/(np.ones(3)@np.linalg.solve(C, np.ones(3))))
r = L-f_hat; chi2 = float(r@np.linalg.solve(C, r)); p = float(stats.chi2.sf(chi2, 2))
c1 = (L[1]-L[0], np.sqrt(C[0, 0]+C[1, 1]-2*C[0, 1])); c2 = (L[2]-L[1], np.sqrt(C[1, 1]+C[2, 2]-2*C[1, 2]))
rng = np.random.default_rng(2); Ls = rng.uniform(-np.log(3), np.log(3), (200000, 3)); Ci = np.linalg.inv(C); one = np.ones(3); w = Ci@one/(one@Ci@one)
fh = Ls@w; rs = Ls-fh[:, None]; nul = np.einsum('ni,ij,nj->n', rs, Ci, rs); frac = float(np.mean(nul <= 11.83))
out = dict(x=x.tolist(), cov_log=C.tolist(), f_hat=float(np.exp(f_hat)), chi2_H1=chi2, p=p, pass_H1=bool(chi2 <= 11.83), c1_logdev_sigma=[float(c1[0]), float(c1[1]), float(c1[0]/c1[1])], c2_logdev_sigma=[float(c2[0]), float(c2[1]), float(c2[0]/c2[1])], null_fraction_pass=frac)
json.dump(out, open("results/N05b_common_factor.json", "w"), indent=1); print(json.dumps(out, indent=1))
