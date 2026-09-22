# PEP725 data request — draft email

**To:** pep725@geosphere.at
**Subject:** Data request: Vitis vinifera phenology, Lower Austria (education/research)

---

Dear PEP725 team,

I am a lecturer at IMC Krems (University of Applied Sciences, Austria), preparing the Master's
course "Machine Learning 1" (WS 2026/27, AI programme). The course's term project asks students
to predict the optimal grape-harvest start for the Krems/Wachau wine region from GeoSphere
station data (Krems, station 46, daily records since 1936), and I would like to ground the
project's labels in real phenological observations rather than a degree-day proxy.

I would therefore like to request the following extract under the research/education data-use
policy:

- **Species:** Vitis vinifera (grapevine)
- **Region:** Lower Austria (ideally all Austrian stations, so I can select those nearest Krems
  an der Donau, ~48.42 N / 15.62 E)
- **Phenophases:** all available stages, with particular interest in ripeness/harvest-related
  phases (~BBCH 81/89)
- **Period:** 1936–present (or the full available range)
- **Format:** whatever is standard (CSV preferred)

**Purpose:** education and research — the data would serve as ground-truth harvest/ripeness
dates in a university ML course on model verification (train/test discipline, leakage, honest
baselines), and possibly in accompanying teaching publications.

Two questions:

1. **Redistribution:** each student works in a private GitHub repository. May a subset of the
   extract (the selected stations/phases) be placed in these private, course-internal
   repositories with the required citation, or should students each register/request access
   individually?
2. **Station coverage:** if easier for you, an indication of which Vitis vinifera stations near
   Krems have long ripeness series would already help me scope the request.

I will of course cite PEP725 and the reference publication (Templ et al. 2018, Int J
Biometeorol) in all course materials.

Thank you very much, and best regards,

Alexander Jung
IMC Krems — University of Applied Sciences
[email / phone]
