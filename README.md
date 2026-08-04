<p align="center">
  <img src="assets/profile-hero-v4.svg" alt="Dinesh Hari, Lead AI Engineer, PhD Candidate, BCG X" width="100%">
</p>

<p align="center">
  <img src="assets/typing-banner.svg" alt="Production ML systems and data platforms · Multi-agent AI architectures · Fractal and governance research, peer-archived · Seven interactive labs live on GitHub Pages · 90+ internal docs, 200K+ words shipped" width="620">
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/dinesh-m-039533189/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
  <a href="https://orcid.org/0009-0003-1036-9477"><img src="https://img.shields.io/badge/ORCID-0009--0003--1036--9477-A6CE39?style=for-the-badge&logo=orcid&logoColor=white" /></a>
  <a href="https://mhdk1602.github.io/python_training/"><img src="https://img.shields.io/badge/LIVE_STUDIOS-mhdk1602.github.io-7C5CFF?style=for-the-badge&logo=githubpages&logoColor=white" /></a>
  <img src="https://komarev.com/ghpvc/?username=mhdk1602&color=7c5cff&style=for-the-badge&label=PROFILE+VIEWS" />
</p>

---

## About

I lead a team at BCG X that builds production ML systems, data platforms, and full-stack AI applications. Most of my work ships through private enterprise repos, so the public ones here are a deliberate sample. Structured curricula, multi-agent architectures, entity resolution on messy real-world data, and a research program on fractal structure in indexes, governance, and markets.

Previously built data platforms at Vanguard across six years of cloud consulting. PhD research focuses on data governance and institutional theory, with empirical work on what the topology of a real lineage graph can and cannot tell you about how well that data is governed.

I write a lot of documentation (200K+ words across projects) because the gap between *it works* and *someone else can maintain it* is where most engineering orgs fail.

**Right now.** Instrumenting governance regimes. Chapter 13 of the curriculum turns decoupling between formal policy and operational practice into something you can measure, and the roadmap (chapters 15-18) extends that into orchestration, data contracts, lakehouse internals, and governance telemetry.

---

## Seven Labs That Run in Your Browser

No install, no notebook server. Each one makes a hard idea visible at the speed of a click.

| Lab | One hard idea, made visible |
|---|---|
| [Indexing Studio](https://mhdk1602.github.io/python_training/indexing-studio.html) | Watch a Hilbert curve fill a 32×32 grid, then see why Iceberg adopted it in 2025. |
| [Orchestration Studio](https://mhdk1602.github.io/python_training/orchestration-studio.html) | Materialize an asset graph in dependency order, then watch a failure's blast radius spread. |
| [Governance Studio](https://mhdk1602.github.io/python_training/governance-studio.html) | Sketch a multi-scale pressure field and watch translation drift compound from regulator to practitioner. |
| [Fractal Graphs](https://mhdk1602.github.io/python_training/fractal-graphs.html) | A time series is a graph in disguise. So is a lineage DAG. |
| [Fractal Studio](https://mhdk1602.github.io/python_training/fractals-governance.html) | Mandelbrot, box-counting, and duplicate-cluster stewardship in one surface. |
| [Ranking Lab](https://mhdk1602.github.io/python_training/ranking-lab.html) | Hybrid search and reranking scored with MRR and NDCG. |
| [Embeddings Bridge](https://mhdk1602.github.io/python_training/embeddings-bridge.html) | From raw text to vectors to grounded retrieval, traced step by step. |

---

## Featured Engineering

| Repo | What it is | Stack |
|---|---|---|
| [`python_training`](https://github.com/mhdk1602/python_training) | Cumulative DE curriculum. 84 notebooks across 17 chapters, a full-stack trading platform, a retrieval lab with citations, and the seven browser labs above. [Live site](https://mhdk1602.github.io/python_training/). | ![Python](https://img.shields.io/badge/-Python-3670A0?style=flat-square&logo=python&logoColor=white) ![TS](https://img.shields.io/badge/-TS-007ACC?style=flat-square&logo=typescript&logoColor=white) ![Next.js](https://img.shields.io/badge/-Next.js-000?style=flat-square&logo=nextdotjs) ![FastAPI](https://img.shields.io/badge/-FastAPI-005571?style=flat-square&logo=fastapi) ![Postgres](https://img.shields.io/badge/-Postgres-316192?style=flat-square&logo=postgresql&logoColor=white) |
| [`galatiq-invoice-processing`](https://github.com/mhdk1602/galatiq-invoice-processing) | Multi-agent invoice pipeline covering extraction, validation, approval, and payment, with rule-based fallback. | ![Python](https://img.shields.io/badge/-Python-3670A0?style=flat-square&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/-FastAPI-005571?style=flat-square&logo=fastapi) ![SQLite](https://img.shields.io/badge/-SQLite-07405e?style=flat-square&logo=sqlite&logoColor=white) ![xAI](https://img.shields.io/badge/-xAI_Grok-000?style=flat-square) |
| [`cursor-hud-themes`](https://github.com/mhdk1602/cursor-hud-themes) | Sci-fi HUD themes for Cursor and VS Code. JARVIS holographic wireframes, neon dragon magenta, arc reactor watermarks, animated borders. | ![CSS](https://img.shields.io/badge/-CSS-1572B6?style=flat-square&logo=css3&logoColor=white) ![VS_Code](https://img.shields.io/badge/-VS_Code-007ACC?style=flat-square&logo=visualstudiocode&logoColor=white) |

## Featured Research

Four Zenodo records across three projects. Zenodo is an archive, so these carry DOIs and version history rather than journal review, and the DOIs below are concept DOIs that always resolve to the current version.

The price-volume paper closes a loop I opened in 2013. My MSc at the Institute of Telecommunications, King's College London, supervised by Enzo De Sena, asked whether the fractal dimension of a stock's price series relates to its average trading volume across NYSE listings, and found a weak but significant association. Thirteen years later I put the same question through DFA, block bootstrap, and cluster-robust panel inference on 488 firms. The coupling is real and it lives within firms, not across them. The forecasting claim did not survive. [Original 2013 report](https://github.com/mhdk1602/fractal-pv-coupling/blob/master/research/lineage/hari_2013_msc_fractal_modelling_kcl.pdf).

| Repo | Result | Artifact |
|---|---|---|
| [`multiscale-governance-descriptors`](https://github.com/mhdk1602/multiscale-governance-descriptors) | Lineage topology under-determines governance maturity, and the negative result is the contribution. A spectral-gap correlation with documentation rate at Spearman `rho = -0.71` collapses to `p = 1.000` under layer-stratified permutation, so the signal was source-staging-mart architecture rather than governance. The node-level classifier that does work reproduces the published centrality finding of Chen et al. (2023) on the same graphs, carried by PageRank and out-degree, with this project's own D1-D4 descriptors absent from the model. | [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.20099999-2f6f8f?style=flat-square&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.20099999) |
| [`fractal-pv-coupling`](https://github.com/mhdk1602/fractal-pv-coupling) | Volatility and volume persistence co-evolve within firms across 488 S&P 500 equities (mean `r = 0.531`, median `0.615`, positive in 92.7% of firms and present in all eleven GICS sectors). The coupling index forecasts none of the ten forward outcomes tested. An earlier positive illiquidity result traced to a share-volume Amihud denominator picking up price level, and under the standard dollar-volume convention the 95% CI rules out any standardized effect above `0.10` SD. | [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.19611543-2f6f8f?style=flat-square&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.19611543) |
| [`hurst-aware-partitioning`](https://github.com/mhdk1602/hurst-aware-partitioning) | Pre-registered benchmark of Hurst-aware chunk-boundary partitioning against TimescaleDB-style and CUSUM baselines on long-range-dependent series. Protocol and scaffolding only, no results on the registered datasets yet. | [![DOI](https://img.shields.io/badge/code%2Fprereg-10.5281%2Fzenodo.20188013-2f6f8f?style=flat-square&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.20188013) [![DOI](https://img.shields.io/badge/paper-10.5281%2Fzenodo.20192400-6ea8fe?style=flat-square&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.20192400) |
| [`fractal-ann-diagnostics`](https://github.com/mhdk1602/fractal-ann-diagnostics) | Now FractalGuard RAG. Authorization decides what a retrieval system is allowed to search, and query-local geometry prices the search effort inside that authorized slice. Indexes build from authorized rows only, and every returned ID is rechecked against policy before emission. | v0.3 draft protocol, DOI reserved but not minted |
| [`fractal-indexing-viz`](https://github.com/mhdk1602/fractal-indexing-viz) | Streamlit views. Hilbert + D2 heatmap, HNSW layers coloured by LID, streaming MFDFA, box-counting walk-through. | companion to the indexing program |
| [`fractal-pv-dashboard`](https://github.com/mhdk1602/fractal-pv-dashboard) | Interactive explorer for the price-volume coupling paper. | [![Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://fractal-pv.streamlit.app) |

**Looking for collaborators** on governance-graph descriptors, fractal indexing benchmarks, and replications of the pre-registered studies. The fastest way to reach me is [LinkedIn](https://www.linkedin.com/in/dinesh-m-039533189/); the fastest way to start is an issue on the relevant repo.

---

## Tech Stack

<p align="center">
  <a href="https://skillicons.dev">
    <img src="https://skillicons.dev/icons?i=python,typescript,react,nextjs,fastapi,flask,graphql,postgres,dynamodb,redis&perline=10&theme=dark" />
  </a>
</p>
<p align="center">
  <a href="https://skillicons.dev">
    <img src="https://skillicons.dev/icons?i=aws,azure,docker,kubernetes,terraform,github,githubactions,pytorch,tensorflow,elasticsearch&perline=10&theme=dark" />
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Snowflake-29B5E8?style=flat-square&logo=snowflake&logoColor=white" />
  <img src="https://img.shields.io/badge/dbt-FF694B?style=flat-square&logo=dbt&logoColor=white" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" />
  <img src="https://img.shields.io/badge/Anthropic_Claude-191919?style=flat-square&logo=anthropic&logoColor=white" />
  <img src="https://img.shields.io/badge/NetworkX-008080?style=flat-square" />
  <img src="https://img.shields.io/badge/Apollo_GraphQL-311C87?style=flat-square&logo=apollographql&logoColor=white" />
  <img src="https://img.shields.io/badge/Hasura-1EB4D4?style=flat-square&logo=hasura&logoColor=white" />
  <img src="https://img.shields.io/badge/Apache_Spark-E25A1C?style=flat-square&logo=apachespark&logoColor=white" />
  <img src="https://img.shields.io/badge/HashiCorp_Vault-FFEC6E?style=flat-square&logo=vault&logoColor=000" />
  <img src="https://img.shields.io/badge/Octopus_Deploy-2F93E0?style=flat-square&logo=octopusdeploy&logoColor=white" />
</p>

---

<details>
<summary><b>What I build at work (private repos)</b></summary>
<br/>

| Project | What it does | Stack |
|---|---|---|
| **CV Pricing Recommender** | ML pricing recommendations served to consultants in production via ClientView. | scikit-learn, FastAPI, React, Azure, Snowflake |
| **Enterprise Data Platform** | Founding architect. 1,100+ commits. 90+ internal docs. | dbt, Snowflake, Python, Kubernetes, Vault |
| **DE Training Curriculum** | 50+ notebooks teaching data engineering through GenAI. | Jupyter, Flask, PostgreSQL, Hasura, Next.js, Claude |
| **Multi-Agent Invoice Processing** | 4-stage LLM pipeline with rule-based fallback. | FastAPI, xAI Grok, SQLite, Pydantic |
| **Healthcare Entity Resolution** | Fuzzy + embedding-based facility matching across databases. | BERT, RoBERTa, GPT-3, spaCy, Annoy |

</details>

---

## GitHub Signal

<p align="center">
  <img src="assets/github-signal.svg" alt="GitHub signal. Most commits ship through private enterprise repos. The public footprint is a deliberate sample of 12 public repos, 4 Zenodo DOIs across 3 research projects, and 7 live studios." width="100%">
</p>

<p align="center">
  <i>Most of my commits live in private enterprise repos. What's public is a deliberate sample, not the whole graph.</i>
</p>

<img src="assets/footer-wave.svg" alt="" width="100%">
