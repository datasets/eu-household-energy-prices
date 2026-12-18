# Fact check: eu-household-energy-prices

Claims to check: the README lede, "What stands out" and caveats, the `description` and the two `views`.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks in the archived Eurostat files (gzipped SDMX-CSV): `nrg_pc_204`, nrg_cons KWH2500-4999, tax I_TAX, currency EUR, 2026-S1: IE 0.3871, DE 0.3618, BE 0.3575, HU 0.1139, MT 0.1268, BG 0.1341, EU27_2020 0.2832 (X_TAX 0.2027); 2021-S1 EU27_2020 0.2203; PPS: RO 0.4689, PL 0.4112, IE 0.3281. `nrg_pc_202`, GJ20-199, KWH unit, I_TAX, EUR: EU27_2020 2021-S1 0.0640, 2026-S1 0.1103, max 0.1244 (2024-S2); SE 0.2201, NL 0.1622, HU 0.0330 in 2026-S1.

Claims not in the data: the licence (Eurostat copyright notice); regulated prices in Hungary, Malta and Bulgaria (national regulated tariffs, widely documented); subsidies netted from 2021 (Eurostat metadata for nrg_pc_204).
