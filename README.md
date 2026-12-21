<picture>
  <source media="(max-width: 600px)" srcset="assets/hero-narrow.svg">
  <img src="assets/hero.svg" alt="Dinesh Hari. Lead AI Engineer at BCG X. PhD candidate in data governance and institutional theory. The background is an endless zoom into the Mandelbrot set." width="100%">
</picture>

<p align="center">
  <a href="https://www.linkedin.com/in/dinesh-m-039533189/"><img src="assets/link-linkedin.svg" alt="LinkedIn" height="34"></a>
  <a href="https://orcid.org/0009-0003-1036-9477"><img src="assets/link-orcid.svg" alt="ORCID 0009-0003-1036-9477" height="34"></a>
  <a href="https://mhdk1602.github.io/python_training/"><img src="assets/link-labs.svg" alt="Live labs at mhdk1602.github.io" height="34"></a>
</p>

<picture>
  <source media="(max-width: 600px)" srcset="assets/plate-01-about-narrow.svg">
  <img src="assets/plate-01-about.svg" alt="About" width="100%">
</picture>

I lead a team at BCG X that builds production ML systems, data platforms, and full-stack AI applications. Most of that work is in private repositories. The public repositories here are a deliberate sample. They hold a data engineering curriculum, a multi-agent pipeline, and a research program on fractal structure in indexes, governance, and markets.

Before BCG X, I spent six years in cloud consulting and built data platforms at Vanguard.

I write a lot of documentation, more than 200,000 words across projects. Most engineering teams, I think, fail in the gap between code that works and code that someone else can maintain.

<picture>
  <source media="(max-width: 600px)" srcset="assets/plate-02-research-narrow.svg">
  <img src="assets/plate-02-research.svg" alt="Research" width="100%">
</picture>

I am a PhD candidate in Information Technology at the University of the Cumberlands. My dissertation asks why organizations adopt data governance and metadata management in the form they do.

Institutional theory holds that organizations adopt a practice for two kinds of reason. Some practices make the organization more efficient, and others are adopted because the organization's environment expects them. DiMaggio and Powell (1983) name three sources of that expectation. Coercive pressure comes from regulators and contracts, mimetic pressure comes from copying peers under uncertainty, and normative pressure comes from the standards of a profession.

I apply that framework to knowledge-intensive professional services firms. These firms are subject to governance pressure on the data they hold, and they pass pressure on through the advice they give. As far as I can find, the empirical data governance literature has not studied them.

The design is a qualitative case study built on interviews with data engineers, data stewards, metadata specialists, and governance leads. The interview protocol uses vignettes, which are short governance scenarios that each isolate one kind of pressure. A participant can reason about a scenario without disclosing anything proprietary.

The fractal research program runs alongside the dissertation. Three of its projects have public Zenodo records, four records in total. The Zenodo archive gives each record a DOI and a version history, with no journal review. Each DOI listed here is a concept DOI, which always resolves to the current version.

<a href="https://github.com/mhdk1602/multiscale-governance-descriptors"><img src="assets/sigil-multiscale-governance-descriptors.svg" alt="" align="left" width="17%"></a>

**[`multiscale-governance-descriptors`](https://github.com/mhdk1602/multiscale-governance-descriptors)** · [DOI 10.5281/zenodo.20099999](https://doi.org/10.5281/zenodo.20099999)

Lineage topology under-determines governance maturity, and that negative result is the contribution. A spectral-gap correlation with documentation rate (Spearman `rho = -0.71`) collapses to `p = 1.000` under layer-stratified permutation. Architecture produced that signal through the source, staging, and mart layers, and governance did not explain it. The node-level classifier that does work reproduces the centrality finding of Chen et al. (2023) on the same graphs through PageRank and out-degree. None of this project's D1 to D4 descriptors is in that model.

<br clear="left">

<a href="https://github.com/mhdk1602/fractal-pv-coupling"><img src="assets/sigil-fractal-pv-coupling.svg" alt="" align="left" width="17%"></a>

**[`fractal-pv-coupling`](https://github.com/mhdk1602/fractal-pv-coupling)** · [DOI 10.5281/zenodo.19611543](https://doi.org/10.5281/zenodo.19611543)

Volatility persistence and volume persistence co-evolve within firms across 488 S&P 500 equities. The within-firm correlation has mean `r = 0.531` and median `0.615`, and it is positive in 92.7% of firms and in all eleven GICS sectors. The coupling index has no firm-conditional forecast power for forward illiquidity. An earlier positive result came from a share-volume Amihud denominator that picked up price level. Under the standard dollar-volume convention, the 95% CI rules out any standardized effect above `0.10` SD.

<br clear="left">

<a href="https://github.com/mhdk1602/hurst-aware-partitioning"><img src="assets/sigil-hurst-aware-partitioning.svg" alt="" align="left" width="17%"></a>

**[`hurst-aware-partitioning`](https://github.com/mhdk1602/hurst-aware-partitioning)** · [code and pre-registration DOI 10.5281/zenodo.20188013](https://doi.org/10.5281/zenodo.20188013) · [paper DOI 10.5281/zenodo.20192400](https://doi.org/10.5281/zenodo.20192400)

This is a pre-registered benchmark of Hurst-aware chunk-boundary partitioning against TimescaleDB-style and CUSUM baselines on long-range-dependent series. The release holds the protocol and the scaffolding. It has no results on the registered datasets yet.

<br clear="left">

<a href="https://github.com/mhdk1602/fractal-ann-diagnostics"><img src="assets/sigil-fractal-ann-diagnostics.svg" alt="" align="left" width="17%"></a>

**[`fractal-ann-diagnostics`](https://github.com/mhdk1602/fractal-ann-diagnostics)** · v0.3 draft protocol

The project is now FractalGuard RAG. Authorization decides what a retrieval system may search, and query-local geometry prices the search effort inside that authorized slice. Indexes are built from authorized rows only, and a second policy decision rechecks every returned ID before emission. A DOI is reserved and not yet minted, and the repository holds no confirmatory finding yet.

<br clear="left">

<a href="https://github.com/mhdk1602/fractal-indexing-viz"><img src="assets/sigil-fractal-indexing-viz.svg" alt="" align="left" width="17%"></a>

**[`fractal-indexing-viz`](https://github.com/mhdk1602/fractal-indexing-viz)** · companion to the indexing program

This Streamlit app shows the fractal mathematics inside production indexes. Its views include a Hilbert curve under a D2 heatmap, HNSW layers colored by local intrinsic dimensionality, a streaming MFDFA spectrum, and a box-counting walk-through.

<br clear="left">

<a href="https://github.com/mhdk1602/fractal-pv-dashboard"><img src="assets/sigil-fractal-pv-dashboard.svg" alt="" align="left" width="17%"></a>

**[`fractal-pv-dashboard`](https://github.com/mhdk1602/fractal-pv-dashboard)** · [open the app](https://fractal-pv.streamlit.app)

This Streamlit dashboard is an interactive explorer for the price-volume coupling paper.

<br clear="left">
<br>

In the price-volume paper I return to a question from my 2013 master's thesis at the Institute of Telecommunications, King's College London. Enzo De Sena supervised that thesis. It asked whether the fractal dimension of a stock's price series relates to its average trading volume across NYSE listings. It found a weak but significant association. Thirteen years later I tested the same question with DFA, block bootstrap, and two-way clustered panel inference on 488 firms. The coupling holds within firms (mean `r = 0.531`) and is about three times weaker across them (`r = 0.18`). The [original 2013 report](https://github.com/mhdk1602/fractal-pv-coupling/blob/master/research/lineage/hari_2013_msc_fractal_modelling_kcl.pdf) is in the repository.

I am looking for collaborators on governance-graph descriptors, fractal indexing benchmarks, and replications of the pre-registered studies. LinkedIn is the fastest way to reach me, and an issue on the relevant repository is the fastest way to start.

<picture>
  <source media="(max-width: 600px)" srcset="assets/plate-03-labs-narrow.svg">
  <img src="assets/plate-03-labs.svg" alt="Labs" width="100%">
</picture>

Seven labs run in the browser with no install and no notebook server. Each lab makes one hard idea visible.

| Lab | One hard idea, made visible |
|---|---|
| [Indexing Studio](https://mhdk1602.github.io/python_training/indexing-studio.html) | Animate a Hilbert curve through a 32×32 grid, then drag a query box and watch the page-fetch count change. |
| [Orchestration Studio](https://mhdk1602.github.io/python_training/orchestration-studio.html) | Materialize an asset graph in dependency order, then watch a failure's blast radius spread. |
| [Governance Studio](https://mhdk1602.github.io/python_training/governance-studio.html) | Sketch a multi-scale pressure field and watch translation drift compound from regulator to practitioner. |
| [Fractal Graphs](https://mhdk1602.github.io/python_training/fractal-graphs.html) | A time series is a graph in disguise. So is a lineage DAG. |
| [Fractal Studio](https://mhdk1602.github.io/python_training/fractals-governance.html) | Mandelbrot, box-counting, and duplicate-cluster stewardship in one surface. |
| [Ranking Lab](https://mhdk1602.github.io/python_training/ranking-lab.html) | Hybrid search and reranking scored with MRR and NDCG. |
| [Embeddings Bridge](https://mhdk1602.github.io/python_training/embeddings-bridge.html) | From raw text to vectors to grounded retrieval, traced step by step. |

<picture>
  <source media="(max-width: 600px)" srcset="assets/plate-04-engineering-narrow.svg">
  <img src="assets/plate-04-engineering.svg" alt="Engineering" width="100%">
</picture>

<a href="https://github.com/mhdk1602/python_training"><img src="assets/sigil-python_training.svg" alt="" align="left" width="17%"></a>

**[`python_training`](https://github.com/mhdk1602/python_training)** · [live site](https://mhdk1602.github.io/python_training/)

This is a cumulative data engineering curriculum with 84 notebooks across 17 chapters. It includes a full-stack trading platform, a retrieval lab with grounded answers, and the seven browser labs above.
<br><sub>Python · TypeScript · Next.js · FastAPI · Postgres</sub>

<br clear="left">

<a href="https://github.com/mhdk1602/galatiq-invoice-processing"><img src="assets/sigil-galatiq-invoice-processing.svg" alt="" align="left" width="17%"></a>

**[`galatiq-invoice-processing`](https://github.com/mhdk1602/galatiq-invoice-processing)**

This four-agent invoice pipeline covers extraction, validation, approval, and payment. Grok does the reasoning, and the pipeline has a deterministic fallback.
<br><sub>Python · FastAPI · SQLite · xAI Grok</sub>

<br clear="left">

<a href="https://github.com/mhdk1602/cursor-hud-themes"><img src="assets/sigil-cursor-hud-themes.svg" alt="" align="left" width="17%"></a>

**[`cursor-hud-themes`](https://github.com/mhdk1602/cursor-hud-themes)**

These are sci-fi HUD themes for Cursor and VS Code. The set has holographic wireframe grids, breathing glows, animated borders, and arc reactor watermarks.
<br><sub>CSS · VS Code</sub>

<br clear="left">

<picture>
  <source media="(max-width: 600px)" srcset="assets/stack-narrow.svg">
  <img src="assets/stack.svg" alt="Stack. Languages: Python, TypeScript, React, Next.js, FastAPI, Flask, GraphQL, Apollo GraphQL. Data: Snowflake, dbt, Postgres, DynamoDB, Redis, Elasticsearch, Apache Spark, Hasura. AI and research: PyTorch, TensorFlow, scikit-learn, LangChain, Anthropic Claude, NetworkX. Platform: AWS, Azure, Docker, Kubernetes, Terraform, GitHub Actions, HashiCorp Vault, Octopus Deploy." width="100%">
</picture>

<details>
<summary><b>What I build at work (private repositories)</b></summary>
<br>

| Project | What it does | Stack |
|---|---|---|
| **Pricing recommender** | ML pricing recommendations served in production. | scikit-learn, FastAPI, React, Azure, Snowflake |
| **Enterprise data platform** | Founding architect. 1,100+ commits. 90+ internal docs. | dbt, Snowflake, Python, Kubernetes, Vault |
| **DE training curriculum** | 50+ notebooks teaching data engineering through GenAI. | Jupyter, Flask, PostgreSQL, Hasura, Next.js, Claude |
| **Healthcare entity resolution** | Fuzzy and embedding-based facility matching across databases. | BERT, RoBERTa, GPT-3, spaCy, Annoy |

</details>

<picture>
  <source media="(max-width: 600px)" srcset="assets/plate-05-signal-narrow.svg">
  <img src="assets/plate-05-signal.svg" alt="Signal" width="100%">
</picture>

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/mhdk1602/mhdk1602/live/signal-narrow.svg">
  <img src="https://raw.githubusercontent.com/mhdk1602/mhdk1602/live/signal.svg" alt="Public activity panel. Contribution counts for the last 256 days and the last 256 weeks, drawn along a Hilbert curve, with counts of public repositories, Zenodo DOIs, and live labs." width="100%">
</picture>

Each node is one day on the left and one week on the right. Both blocks run in time order along an order-4 Hilbert curve, so days that are close in time stay close on the page. A scheduled job redraws the panel every day from the public record. Most of my commits are in private repositories, so the public graph is a sample.

<img src="assets/divider.svg" alt="" width="100%">

<sub>Code in <a href="https://github.com/mhdk1602/mhdk1602/tree/main/engine">engine/</a> draws every panel on this page, and nothing is fetched from a widget service. The banner is the Mandelbrot set at the Misiurewicz point M(4,1), where the set is asymptotically self-similar (Tan Lei, 1990). A magnification of 2.3438 with a turn of 1.34 degrees returns the same picture. The zoom therefore has no last frame. Each sigil is a Julia set whose parameter comes from a hash of the repository name. The five section plates run in order of Hausdorff dimension, from the Cantor set at 0.6309 to the Hilbert curve at 2.</sub>
