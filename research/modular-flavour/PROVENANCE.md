# Provenance of the import

Origin: the run's own local repository (not published), commit `f6425917a8dde432bb33d6404b8ee5dc90fe7edc` (2026-12-15), copied without its virtual environment and without its auto-loaded agent instructions (`CLAUDE.md`, removed here because it was stale and contradicted the corrected results).

Rerun commands, controls first (from this folder, Python with numpy, scipy, sympy, mpmath):

```
python experiments/V01_benchmark_W2.py      # control: published A4 benchmark to 1e-4
python experiments/census_seesaw.py         # see-saw census and its validations
python experiments/K13b_a4_bounds_check.py  # CKM convention control (Model B of 2012.13390)
python experiments/K22c_sourced_inputs.py   # FOUNDATION forms with sourced inputs
```

Evidence maturity (SEED-G 0-5 scale, docs/CANDIDATE_INTERCHANGE.md of clickbytes/SEED-G): modular-flavour random-target result 2 (controlled reproduction inside the run, not yet in this repository); quark-only closure 2; FOUNDATION forms K22c 2 (two independent agreements with this repository's E1 and lambda-verdict numbers); GUT common factor N05b 1.

Status of the export: the SEED-G dependency audit of the lab's knowledge flow (clickbytes physics/SEED-SCOPE-2026-12-14.md) is pending.

## SHA-256 of results and sources

- `results/D1_stage1.json` db8807792ce2156ac55de9c14c4f0f40406b800e7fe52327415b25d4a33384c4
- `results/D1_stage2.json` e28520a062226206f4530fecbe53a88d0f846e3f6854d59caf670609010d7016
- `results/D1_stage3_gcp.json` 213528d92f4edf9914a30b76ff5cdd34f492f3fd851eaf4db955d7545f72190b
- `results/D1_stage3_gcp_pole.json` 4f82ed238e8d988088a03b7fe001ac836068c538b877d61e47dfb8c89fb441e4
- `results/D1_stage3_polish.json` 75c33e83928af7cd6cf260e383226a9badc4c923c5d98e865973de32ba7ddee5
- `results/D1_stage4_seesaw.json` f48d6bb69f560a533cc62c837688c25e4fbee07228adf35fc6d18d1efc1c5061
- `results/D1_stage4b_rescan.json` f8c22900b400ea95e401dfacd90d3d618b8e3f1bbd57c199c272cacc4ead918a
- `results/F01_npa_chsh.json` c12fdbe21f54b8a7e9987441a29e5b21eadd18df9aa57147cf9efb30ce4ff144
- `results/G04_spectral_dimension.json` 4fe0b4a045506dda04d84538dacf2a847788b1cef50e988d8000158f7e0a3bee
- `results/G04v2b_spectral_dimension.json` c61cd5ba996408d0b169d5d2a01d41c5258e8736e8f0a9d0fa01bd0532c1e2fd
- `results/K13_quark_tau.json` 0b3412916195f71726edaddf33fbc4ecb5d99859881092a0cd8ad9e0978995a3
- `results/K13b_a4_bounds_check.json` f0687981205e1d89ba64b170c17dd6a4f4682a41551514650eee3e6ec45fc71b
- `results/K22_as_higgs.json` 9a9f1766151b5f536c1f363310ebb2e608c5b123cdbbd1c432a8cf65579a8ff3
- `results/K22_refined.json` 9852b58432759201e2847031e59388685b5c470964e46e879416f9f74698904a
- `results/K22b_as_higgs_nuisance.json` 8a954446e71bf492acad543a862f078055ec13e0a18975ce809ba5844b0a62ff
- `results/K22c_sourced_inputs.json` e93128178473843eafe3dd7d712e06a0333217b785953c8100946d7cca0fe88b
- `results/N01_simple_forms.json` 36f3746a02d5c28a60f5e33a6a542a37653f32c26919de7011a3ad61be2858ef
- `results/N02_koide.json` b091adc505e057b25e47e2a72f344254f143a1f93ed72b3c48ba4b12b7791a91
- `results/N03_koide_neutrino.json` d9cb77823d5862a9ac086102df5d758a6df1df8fc05fc6df2720686b64212e44
- `results/N04_koide_lookelsewhere.json` 14c3a7dc41fe0c6caecbffaf614a02f3fe384229897bcf862f15d7aadd2acb6c
- `results/N05_gut_mass_relations.json` e54263114b88c07b4be887dc0a8495036a1b9e4c6b692e021df8f92ec10d8849
- `results/N05b_common_factor.json` 5fb001afba74b1dc5dad48e1a04f3c2efdda9b804aa69dcfe317bcb276d3d7dc
- `results/R01_inventory.json` 5f41ed3b4d6d126b7908a1aee232aae934aac9bc30ca3487a1a24fdc60964025
- `results/R02_anomaly.json` 7500a9462298764ef714357640d95e5af5735e84b895ee1a456416a0c409add2
- `results/R02c_ngen.json` d178464173bdbde14266a5b03cdb0683792a0f29557458dcec3c325574d9fea3
- `results/R02d_family_u1.json` 67b583f703a26e1d0ffcdbe313992bc92b3615573ceff8e18dc6868b0ccc68d6
- `results/R03a_accounting.json` 673aafb8a7a3bd54081c2f0da36c80e941193fc011510e2f898d737b18e592ff
- `results/R03a_weinberg_tau.json` 0ad0f7136be6594b5d1c1f71c4cf5092a10de7e276c87ab4e43facabc51548b2
- `results/R03b_accounting.json` 42b47448051e84990152b9a3ba937b16fc80214e7ced3c1e058bd6e2fc2d95d7
- `results/R03b_challenge_lowsum_polish.json` 0824fef2184a7330890e3066c5f56444212f17b6ae9b8f9f114eb92719b269e4
- `results/R03b_challenge_sum_mnu.json` 21da3d8dc03cd4a439cbf905d2f27f5f7effbd1d1a2d336e9833c1d3f17e654f
- `results/R03b_seesaw.json` 7277cf686514be125b8eb9d47663b992aa83ddf1a18f3fdf6d192b4b3ad86252
- `results/R03c_challenge_sum_mnu.json` c30cb3bb818b282d57119a0ca3a948b5b4af94e9487c69d2f487a40d76ba3bc0
- `results/R03c_s4.json` b6f836d6a98907d56022ed4037087afeaab5ae3776bc18cefcf6581829016329
- `results/R03c_swapcheck.json` 6332eb3fc40c65947a88fa09dc0d77a62b345fd6f10beec31c972d03e553fc61
- `results/R05a_gauge_unification.json` 6de9d60889819868477de1e40258fd160fb1a04d738e9a8b27aa6ac05a5c37f9
- `results/R05b_mssm_alpha3.json` b89193c4894271fe66addcdd8397d76cf4e08682d6daa74634944dd6d50a5f8e
- `results/R07a_litim_sannino.json` 7c99bfbb4a16843a16bd2fc5f0621e184cc8064f961786cae2a129904beda604
- `results/R07b_ls_four.json` 88baa1156832b310c89b11ce119ffd8109f04d0c63e564ea0841bfb8c192b566
- `results/R08F2_foundation_3loop.json` 74339168f2c4ede504a5f25abc6afae04df014f12612c1f9163427a2e157da4d
- `results/R08F_foundation.json` be022f00a186733f983e948b0a665fd311328ccfb1938dc5996213100539e3c4
- `results/V01_benchmark_W2.json` 67973d726f38d96904c29d87626a0ca3a0ce5ab3dd8ff48376d3a17eee80c4cc
- `results/census_dedupe.json` 156b97b174f7345ddf69c56601d6681821496c241044334354497a14a708bc71
- `results/census_generator.json` 69aa1dce2509553e1e1da86965211c25f61ed78dabd8561f395272ab2d90d961
- `results/census_seesaw.json` 488c940c465e0abee203f3a4d684bf9959fb02e08e58212ec84cec258b379ec3
- `results/records.jsonl` ed2dbc41ff166f4993c8d5fcab2a2db6fba61cfa3e843661ba24c12d62aa695c
- `results/review_n05b_windows.json` 5a06fd3c0b6aaea64cf656e530860d65c8f1e688323ae0a438fc4a6d38d8126c
- `sources/CONTEXT.md` 87a419c3d86722b2a4ad6dadf80cd94aa14dc522570fda89af6d0d5441057cb7
- `sources/as_higgs.md` f8d573e6dcf58d4706822702840e3395df59b09131de47407c57bffc4b273b2d
- `sources/cosmo_sum_mnu.md` 9d497272c60856b4b9b10cb6600bed40456f39e21a1f645c904e28cc101b67e5
- `sources/data_neutrino_leptons.json` 43b716fa3d5de1e577294c3d9ff415fd7284c5b679293390a93230a1d7203c44
- `sources/litim_sannino_betas.md` 2e2d985a14abf33dd772547ee045fa20fe3e3d36b2d255403d60f8dce42b36a5
- `sources/modular_benchmarks.md` 5c8821126a469e494a81680678f984c6135c5162435419fadfba6f7b790d9c7d
- `sources/modular_benchmarks_check.md` d4dfabf0c15b7d8398b64460f8eed05444f95db38b4b6827bd9f993892efb936
- `sources/quark_benchmarks.md` ba2494cf9ec210d20efa0b03d7c1959aa591a2f3da5fa448e826b57e428865e9
- `sources/quark_benchmarks_check.md` a14fc085f02382ea68dd4e8d75459b3a3b6564e5625aecbc51f9235e2e1b457f
- `sources/sm_rge.md` c44df4ca9cc4dc2f8622ae7c76c9cc55516bde69b77b37ce581b7c15e636e9a2
- `sources/sm_rge_3loop.md` 5f749b36488bfc61f737ba55a7226a85036bc25a7a0b96605880861c89901969
