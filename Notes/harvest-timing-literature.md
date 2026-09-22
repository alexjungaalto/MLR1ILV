# Optimal harvest timing (Track B) — literature & datasets

Research notes for the M10 Track-B term project ("When should the harvest (Lese) start?").
Collected 2026-08-30. Purpose: (a) ground the task in real literature, (b) find open datasets
with **actual harvest dates** that can validate or replace the GDD-threshold proxy label.

## Datasets (harvest dates & phenology — the ground truth the proxy label needs)

| Dataset | What it is | Access | Track-B use |
|---|---|---|---|
| **Daux et al. 2012 GHD database** | ~380 grape-harvest-date series, Western Europe, back to 1354 (93% France; also CH/IT/ES/LU) | Open; [paper (Climate of the Past)](https://cp.copernicus.org/articles/8/1403/2012/), [download at NOAA NCEI](https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=noaa-historical-13194), DOI 10.25921/2xg2-mt70 | Real harvest-date labels; pair a long series with nearby weather for a "does the proxy hold?" extension |
| **Beaune 1354–2018** (Labbé et al. 2019) | Longest *homogeneous* single GHD series, 664 years, Burgundy | Open; [Climate of the Past](https://cp.copernicus.org/articles/15/1485/2019/) with data supplement | Cleanest single-series ground truth; also a striking warming/shift narrative (post-1988 break) |
| **Austrian extreme harvest dates 1523–2007** (incl. **Klosterneuburg**) | Extreme grape harvest data of Austria, Switzerland, France vs. temperature reconstructions | [Theor. Appl. Climatology paper](https://link.springer.com/article/10.1007/s00704-011-0410-3) (data via authors/supplement) | The Austrian link — Klosterneuburg is ~50 km from Krems; candidate real-label source for the region |
| **PEP725** (Pan-European Phenology) | Open phenology DB since 1868, 30+ countries; ~10% of records are **fruit-ripeness** observations; includes *Vitis vinifera*; managed at GeoSphere Austria | [pep725.eu](https://pep725.eu/project/) (free registration); [Templ et al. 2018 overview](https://link.springer.com/article/10.1007/s00484-018-1512-8), [2026 15-year review](https://doi.org/10.1111/nph.70869) | Austrian *Vitis* ripeness dates near Krems = real labels aligned with station-46 weather |
| **GeoSphere PhenoWatch / Data Hub** | Austrian phenological observations back to 1851 (bud burst → ripening), citizen-science + historical | [phenowatch.at](https://www.phenowatch.at/), [data.hub.geosphere.at](https://data.hub.geosphere.at/) | Same provider as station 46 — one API story for weather **and** phenology labels |

## Literature (models & ML for harvest/phenology prediction)

**Classic phenology / climate-signal papers (framing + baselines):**
- **Cook & Wolkovich 2016**, *Climate change decouples drought from early wine grape harvests in France*, [Nature Climate Change](https://www.nature.com/articles/nclimate2960) — 400 years of harvest dates; post-1981 warming drives early harvests without drought. The course's distribution-shift story (train 1936–1990, test 2000+) in published form. Accessible press summary: [NASA](https://www.nasa.gov/news-release/nasa-study-finds-climate-change-shifting-wine-grape-harvests-in-france-and-switzerland/), [Carbon Brief](https://www.carbonbrief.org/climate-change-brings-early-grape-harvests-for-french-wine/).
- **Parker et al.**, *General phenological model (GFV) for flowering and veraison of Vitis vinifera* ([ResearchGate](https://www.researchgate.net/publication/229985696_General_phenological_model_to_characterise_the_timing_of_flowering_and_veraison_of_Vitis_vinifera_L)) — the canonical GDD-style process model; exactly the "sane baseline" a Track-B ML model must beat.
- GDD-based phenology models: [high-resolution cumulative-degree-day grapevine model](https://www.researchgate.net/publication/257837057_A_High-Resolution_Cumulative_Degree_Day-Based_Model_to_Simulate_Phenological_Development_of_Grapevine); [table-grape GDD phenology model, OENO One](https://oeno-one.eu/article/view/1833); [simple phenology model for a non-traditional zone, Int J Biometeorology 2024](https://link.springer.com/article/10.1007/s00484-024-02686-6).
- Warming-effect magnitude for Central Europe (Slovakia, close analog to Lower Austria): harvest advanced ~8–10 days; [PMC8161217](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8161217/). Statistical detection of phenology change: [Agr. Forest Meteorology 2023](https://www.sciencedirect.com/science/article/abs/pii/S0168192323003726).

**ML papers (what the students' LLM will effectively reproduce):**
- **PhenoTracker** (2025): RNN over daily weather (temp, RH, dew point, precip, wind) on a 20-year, 20-cultivar dataset; beats GDD baselines for budbreak/bloom/veraison (RMSE ~1–9 days). [ACM ICPP workshop](https://dl.acm.org/doi/10.1145/3750720.3758079).
- **Calibrating biophysical models for grape phenology via multi-task learning** (2025): hybrid — a recurrent net predicts daily GDD-model parameters from weather. [arXiv:2508.03898](https://arxiv.org/pdf/2508.03898).
- **Grapevine yield from agroclimatic patterns** (ML, related target): [Sciencedirect S1881836618302106](https://www.sciencedirect.com/science/article/abs/pii/S1881836618302106).
- Adjacent (in-field ripeness sensing, out of course scope but good "what industry does" slides): grape maturity from VIS/NIR spectra + ML ([ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S030881462202283X), [PMC11986167](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11986167/)); satellite time-series yield prediction ([ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S2352938521000215)).

## Implications for the Track-B design

1. **The task is real and published** — harvest/veraison date prediction from weather is an active ML
   literature (PhenoTracker, hybrid GDD-RNN), and GDD-style process models are the standard
   *published* baseline. Track B's "beat the climatological mean date" baseline can cite GFV as the
   grown-up version.
2. **Real labels exist** — the GDD-threshold proxy label is defensible for teaching, but PEP725 /
   PhenoWatch *Vitis* ripeness observations (same provider as station 46!) or the Klosterneuburg
   extreme-harvest series could supply **actual Austrian harvest dates**. Best upgrade path:
   check PEP725/PhenoWatch for stations near Krems; if coverage is thin, keep the proxy and offer
   Beaune 1354–2018 as the "validate the proxy elsewhere" extension.
3. **The shift story is published** — Cook & Wolkovich 2016 is precisely the course's
   "train on the cooler past, test on the warm present" verify-target; one slide, big credibility.
4. **Open item**: fetch PEP725/PhenoWatch *Vitis vinifera* ripeness records for Lower Austria and
   check overlap with station 46 (1936–) before committing the refsol to the proxy label.

## Alternative ripeness proxies (checked 2026-08-30)

Beyond the GDD-threshold proxy, three candidate label sources — ordered by course fit:

1. **Klosterneuburg Reifeverlauf (best real-ripeness proxy).** HBLA/Bundesamt Klosterneuburg
   measures **must weight (°KMW), total/malic/tartaric acid, pH weekly** at multiple sites in
   Lower Austria / Vienna / Burgenland during ripening — the professional definition of harvest
   timing ("pick when KMW crosses the target"). Published as **annual PDF reports, 2014–2026**
   at [weinobst.at/dienstleistungen/reifeverlauf.html](https://www.weinobst.at/dienstleistungen/reifeverlauf.html).
   Caveats: ~12 seasons only (n≈12 yearly labels), PDF tables need extraction — which is itself
   a perfect LLM-first data-wrangling exercise ("steer the LLM to parse the PDFs, verify the
   numbers"). No API/CSV.
   **→ DONE 2026-08-30:** all 136 weekly PDFs (2014–2026) scraped and parsed into
   `refsol/data/klosterneuburg_reifeverlauf_2014-2026.csv` (3,664 rows; incl. real `Lese KW`
   harvest-week markers per plot — 81 for Grüner Veltliner alone). See
   `refsol/data/README-kmw.md`; parser: `refsol/data/parse_kmw_reifeverlauf.py`.
2. **Satellite multispectral time series (Sentinel-2), NOT plain aerial photos.** Free
   Copernicus data since 2015 (10 m, ~5-day revisit); literature shows NDVI/EVI time series
   track grapevine phenology and correlate with accumulated GDD, peaking around veraison
   ([Frontiers in Horticulture 2026](https://www.frontiersin.org/journals/horticulture/articles/10.3389/fhort.2026.1816162/full),
   [satellite-vs-ground vineyard phenology](https://www.researchgate.net/publication/233652050_A_Comparative_Study_of_Satellite_and_Ground-Based_Vineyard_Phenology),
   [Sentinel-2 canopy/inter-row characterisation, OENO One](https://oeno-one.eu/article/view/7703)).
   Caveats: NDVI sees the **canopy, not berry sugar** (vegetative proxy only); 10 m pixels mix
   vine rows with inter-row vegetation (the literature's main headache); cloud gaps; only ~11
   seasons. Tooling (Copernicus API, cloud masking) far exceeds the course's uv+sklearn stack —
   fits an ambitious Track-A-style extension, not the Track-B default.
3. **Plain aerial photographs (orthophotos): no.** Austrian orthophoto flights are RGB and
   ~every 3 years — no temporal density within a season, and ripeness is not visible in RGB from
   above. Aerial imagery only becomes a ripeness signal as *multispectral time series* (case 2)
   or drone-based VIS/NIR at berry level (research setting, no open Wachau data).

**Course verdict:** keep the GDD proxy as the Track-B default (~90 labels, zero dependencies);
offer **Klosterneuburg KMW** as the "real ripeness" upgrade (small-n honesty lesson + LLM PDF
extraction rep); park Sentinel-2 as an advanced Track-A pitch option.

## Similar ripeness-monitoring datasets across Europe & US (surveyed 2026-08-30)

Klosterneuburg-style weekly ripeness monitoring exists in several regions — ranked by data
accessibility:

1. **Luxembourg — Institut viti-vinicole (IVV), Mosel** ⭐ best format. Weekly
   Oechsle/acidity per site & variety, published as **native Excel files**, current season +
   archive **back to 2010**, three networks (IVV sites, private growers OPVI, Vinsmoselle
   co-op). Open download:
   [current](https://agriculture.public.lu/de/weinbau/rebenanbau/aktuelle-reifemessungen.html) ·
   [archive](https://agriculture.public.lu/de/weinbau/rebenanbau/archiv-reifemessungen.html)
   (verified: ~17 seasons of .xls/.xlsx directly linked).
2. **USA — Cornell "Véraison to Harvest" (New York)**. Weekly fruit-composition tables
   (berry weight, **Brix**, pH, TA, YAN) by variety × region (Finger Lakes, Lake Erie, Long
   Island, Hudson Valley), **2007–present**, PDF newsletters openly archived in Cornell
   eCommons (e.g.
   [2008 issue](https://ecommons.cornell.edu/bitstream/handle/1813/110342/2008-veraison-to-harvest-issue-06.pdf),
   [2020 issue](https://ecommons.cornell.edu/bitstream/handle/1813/110320/2020-veraison-to-harvest-issue-01.pdf));
   index at [CALS newsletters page](https://cals.cornell.edu/viticulture-enology/research-extension/veraison-harvest/newsletters).
   Same PDF-extraction rep as Klosterneuburg; ~19 seasons.
3. **Switzerland — Agrometeo/Agroscope [Reifeverlauf](https://www.agrometeo.ch/de/weinbau/reifeverlauf)**.
   Monitoring **since 2000** (Changins, Pully, Leytron, Gudo, Cugnasco; since 2007 Wädenswil,
   Stäfa) + cantonal parcels; interactive viewer only — **no documented CSV export/API**
   (Agrometeo is on [opendata.swiss](https://opendata.swiss/de/dataset/agrometeo), so worth an
   ask). Canton Valais runs its own
   [contrôle de maturité](https://www.vs.ch/web/sca/controle-de-maturite-des-raisins).
4. **Germany — DLR Rheinland-Pfalz & LWG Bayern**: weekly Reifemessungen (Oechsle, acidity)
   during autumn, but published inside newsletter PDFs
   ([example DLR Mosel](https://www.dlr.rlp.de/Internet/global/themen.nsf/(DLR_RLP_Aktu_ALL_XP_RD)/A5B7F462323686AFC1258CEC004A0B28/$FILE/kis250820_06_Reifemessung_Herbstvorbereitung_Traubensaft.pdf));
   scattered, no clean archive.
5. **France — IFV regional "suivi maturité"** networks (weekly berry sampling, results every
   Tuesday in season; [method](https://www.vignevin-occitanie.com/fiches-pratiques/la-maturite-des-raisins-noirs/));
   bulletins are per-region and scattered — no central open archive.

**Course angle:** Luxembourg (Excel, 2010–) and Cornell (PDF, 2007–) are the two realistic
companions to the Klosterneuburg CSV. They enable a *ripeness transfer test* mirroring S8:
train a KMW/Brix-trajectory or harvest-week model on Austrian plots, test on Mosel-Luxembourg
or Finger Lakes plots — different climate, different varieties, same question. Also good
Track-A pitch fodder for students who want a non-Austrian wine dataset.

## PhenoWatch / PEP725 access check (verified 2026-08-30)

- **GeoSphere Data Hub API has NO phenology dataset.** The full `/v1/datasets` list
  (dataset.api.hub.geosphere.at) is meteorology only (klima-v2, spartacus, inca, …). The
  "one API story" hope does **not** hold — station-46 weather and phenology labels are
  different access paths.
- **PhenoWatch itself has no self-service download** — the research pages offer interactive
  maps only.
- **PEP725 is the actual access route, and it is by EMAIL REQUEST**: direct downloads are
  currently unavailable; requests go to **pep725@geosphere.at** with data-use purpose
  (research/education vs. commercial), species, region, and period. Sample data is CC BY-4.0
  with required citation.
- **The data exists and is substantial**: 13.4M records 1775–2024; **Austria: 1,662 stations,
  734,117 records**; *Vitis vinifera* is in the DB (top-20 most-downloaded species; 71 BBCH
  growing stages incl. ripeness phases). Austria is one of the largest contributors after DWD.
- **Consequences for Track B**:
  1. **Email PEP725 now** (lead time!): request *Vitis vinifera*, Lower Austria, all phases
     (esp. ripeness ~BBCH 89), 1936–present, stated purpose "education/research (ML course)".
  2. **Check the license before putting label data in student diary repos** — CC BY-4.0 for
     samples, but confirm redistribution terms for the requested extract.
  3. **Keep the GDD proxy label as the refsol default** — it needs no external request and its
     leakage trap is pedagogically valuable; PEP725 real labels become the upgrade/extension
     if the request lands in time and covers the Krems area.
