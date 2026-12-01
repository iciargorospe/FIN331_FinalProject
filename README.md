# FIN331 Final Project: Did Academic Research Kill the Anomalies?

**Team 7 | Lehigh University | FIN331: Data and AI in Finance**

**Final research branch:** `main` (209-anomaly analysis, robustness checks, and interactive website)

**Live Website:** https://iciargorospe.github.io/FIN331_FinalProject/

**Final Presentation:** [Google Slides (editable)](https://docs.google.com/presentation/d/1R6xyKjikb5Z06KBVvdPfuve0PYq_3NYxVwiu-ZpY7m0/edit) | [PowerPoint in this repository](FIN331_FinalPresentation.pptx)

**Repository and website source:** https://github.com/iciargorospe/FIN331_FinalProject

The live GitHub Pages website presents the full 209-anomaly study. The code, saved results, tests, and supporting documentation are in this same repository. Historical checkpoint branches are retained for reference.

## Project Overview
Our project investigates whether investment anomalies become less profitable after academic research about them is published.

An investment anomaly is a pattern in stock returns that appears to offer a predictable investment opportunity. Once researchers publish an anomaly, more investors may learn about and trade the strategy, potentially reducing its profitability.

We investigate three main research questions:

1. Do investment anomalies become less profitable after publication?
2. Which types of anomalies are more likely to remain profitable?
3. Does trading difficulty help explain which anomalies continue to perform well?

Our final analyses address the first question and explore differences across anomaly categories for the second. We investigated data for the third question, but could not reliably match actual trading-difficulty measures to our portfolios. We therefore report it as a limitation, not as an answered question.

## Data
We use the October 2026 release (`202610`) of the Open Asset Pricing (OpenAP) dataset, developed by Andrew Chen and Tom Zimmermann.

Data are accessed using the `openassetpricing` Python package (version 0.1.0).

We download:
- Signal documentation containing publication years, original sample periods, and economic categories.
- Monthly long-short (`LS`) portfolio returns from the original-paper (`op`) portfolio collection.

These returns are calculated by OpenAP using each anomaly's original-paper portfolio construction. We do not construct the underlying stock portfolios ourselves.

Returns are expressed as percentages per month.

### Full-Sample Selection
The OpenAP documentation contains:
- 331 unique signals.
- 212 signals classified as `Predictor`.
- 114 signals classified as `Placebo`.
- 5 signals classified as `Drop`.

We selected the 212 Predictor signals for our primary research sample.

To ensure sufficient data for comparisons, we required at least 24 monthly return observations in both the original research sample and post-publication period.

This left 209 eligible anomalies.

The excluded anomalies were:
- `Activism1`: 14 post-publication observations.
- `Activism2`: 14 post-publication observations.
- `PatentsRD`: no post-publication observations.

### Final Analysis Dataset
Our full-sample dataset contains 135,466 anomaly-month observations:

| Period | Observations |
|---|---:|
| Original Sample | 73,796 |
| Pre-Publication Gap | 8,952 |
| Post-Publication | 52,718 |
| **Total** | **135,466** |

Each observation represents one anomaly in one calendar month.

We exclude observations before the original research sample and during the publication year from our primary analyses.

We exclude the publication year because our metadata identifies publication years rather than exact publication dates.

## Methodology
### 1. Descriptive Analysis
For each anomaly, we calculate its arithmetic average monthly long-short return during:

- The original research sample.
- The pre-publication gap.
- The post-publication period.

We then compare original-sample returns with post-publication returns.

Our overall descriptive statistics weight each anomaly equally, regardless of the number of monthly observations available.

### 2. Individual Statistical Tests
For each anomaly, we test whether its average monthly return differs between the original research sample and post-publication period.

We use:
- Two-sided tests.
- Newey-West standard errors with 12 monthly lags.
- An approximation treating the separated original and post-publication periods as independent when combining standard errors.
- Benjamini-Hochberg adjustment across all 209 tests, using a 5% false discovery rate.

### 3. Panel Regressions
We estimate panel regressions of monthly anomaly returns on two indicators:

- `post_sample`: equals 1 after the original research sample ends, including the pre-publication gap and post-publication period.
- `post_publication`: equals 1 only during the post-publication period.

The `post_sample` coefficient captures the change from the original research sample to the pre-publication gap.

The `post_publication` coefficient captures the additional change from the gap to the post-publication period.

The sum of these coefficients measures the overall original-to-post-publication difference.

We include anomaly fixed effects in both models and calendar-month fixed effects in our preferred specification.

Standard errors are clustered by calendar month.

To handle the full dataset efficiently, we use sparse matrices to absorb fixed effects rather than constructing a large dense dummy-variable matrix.

### 4. Economic Category Analysis
We group anomalies into 35 economic categories and calculate category-level average returns, changes in profitability, and the proportion of anomalies experiencing declines.

We distinguish categories with at least five anomalies from smaller categories when presenting comparisons.

These comparisons are exploratory rather than formal tests of differences between economic categories.

### 5. Equal-Length Robustness Check
We also compare equally long original-sample and post-publication periods.

For each anomaly, we select the last N available original-sample observations and the first N available post-publication observations, where N is the smaller of the two sample sizes.

We repeat the individual anomaly tests and Benjamini-Hochberg adjustment on these observations.

This tests the sensitivity of our original-to-post comparisons to the selected observation windows. It does not independently retest the additional post-publication regression coefficient.

## Primary Full-Sample Results
### Descriptive Results
Average monthly returns, weighted equally across anomalies:

| Period | Average Monthly Return |
|---|---:|
| Original Sample | 0.6911% |
| Pre-Publication Gap | 0.4372% |
| Post-Publication | 0.3095% |

The average original-to-post-publication decline was 0.3816 percentage points per month.

Overall, 181 of 209 anomalies (86.6%) experienced lower average returns after publication.

### Statistical Significance
Of 209 anomalies:
- 54 had statistically significant changes before multiple-testing adjustment.
- 30 had statistically significant changes after Benjamini-Hochberg adjustment.
- All 30 BH-significant changes were declines.

### Panel Regression Results
All coefficients are measured in percentage points of monthly return.

| Model | Coefficient | Estimate | p-value |
|---|---|---:|---:|
| Without Month FE | Post-sample | -0.2251 | 0.00155 |
| Without Month FE | Additional post-publication | -0.1477 | 0.06034 |
| Without Month FE | Total original-to-post | -0.3727 | <0.00001 |
| With Month FE | Post-sample | -0.2171 | 0.00040 |
| With Month FE | Additional post-publication | +0.0097 | 0.88370 |
| With Month FE | Total original-to-post | -0.2073 | 0.01106 |

Our preferred specification includes calendar-month fixed effects.

Under this specification, the overall decline remains statistically significant, but we do not detect an additional statistically significant decline specifically after publication. The additional post-publication estimate is imprecise: its 95% confidence interval runs from **−0.1206 to +0.1400 percentage points per month**. Thus, we cannot rule out a meaningful further decline or conclude that publication has no effect.

The conclusion also depends on the model. Without calendar-month fixed effects, the additional change is −0.1477 pp/month (p = 0.0603); after winsorization it is statistically significant in that *nonpreferred* specification (p = 0.0252). In the preferred specification with month fixed effects, the additional change remains insignificant both before and after winsorization. These are associations, not causal publication effects.

### Comparison with Previous Research

McLean and Pontiff (2016), *Does Academic Research Destroy Stock Return Predictability?*, studied 97 return predictors and reported portfolio returns **26% lower out of sample** and **58% lower after publication** relative to original-sample returns. Our 209-anomaly descriptive comparison finds a roughly 55% original-to-post-publication decline, but the datasets, methods, and time periods differ. These percentages should not be treated as directly equivalent estimates of publication's causal effect. [Journal of Finance paper](https://doi.org/10.1111/jofi.12365).

### Economic Category Results
We identified 35 economic categories, including 20 with at least five anomalies.

Among categories with at least five anomalies, volatility, momentum, and liquidity showed some of the largest average declines.

External financing and profitability showed comparatively smaller declines.

We have not formally established that these differences between categories are statistically significant.

### Equal-Length Robustness Results
Using equally long original and post-publication observation windows:

- 172 of 209 anomalies (82.3%) experienced declining returns.
- 21 anomalies had BH-significant declines.
- No anomalies had BH-significant increases.
- The average monthly decline was 0.3740 percentage points.
- 188 of 209 anomalies had the same direction of change as in the primary analysis.

The overall descriptive pattern remains similar, although individual significance findings are sensitive to the observations selected.

## Additional Analyses and Robustness Checks
### Full-Sample Trading-Cost Sensitivity
We extended our hypothetical trading-cost analysis to all 209 anomalies.

| Assumed monthly cost | Average post-publication net return | Anomalies with positive average net returns |
|---|---:|---:|
| 0 bps | +0.3095% | 174 / 209 |
| 25 bps | +0.0595% | 101 / 209 |
| 50 bps | -0.1905% | 46 / 209 |

These scenarios subtract assumed monthly costs from gross returns. They are not estimates of actual transaction costs, and positive average net returns do not necessarily imply statistically significant profitability.

Analysis: `full_sample_economic.py`
Output: `outputs/full_sample_economic.csv`

### Winsorized Regression Robustness
We capped monthly returns at the pooled 1st and 99th percentiles and reran our panel regressions.

In our preferred model with anomaly and calendar-month fixed effects:
| Coefficient | Original estimate | Winsorized estimate | Winsorized p-value |
|---|---:|---:|---:|
| Post-sample | -0.2171 | -0.1780 | 0.00023 |
| Additional post-publication | +0.0097 | +0.0250 | 0.65048 |
| Total original-to-post | -0.2073 | -0.1530 | 0.02126 |

Coefficients are percentage points of monthly return.

The overall decline remains statistically significant, while the additional post-publication change in the preferred model remains statistically insignificant. However, in the model **without** calendar-month fixed effects, the additional post-publication decline becomes statistically significant after winsorization (p = 0.0252). This specification sensitivity reinforces the uncertainty around a publication-specific change.

Analysis: `full_sample_winsorized_regression.py`
Output: `outputs/full_sample_winsorized_regression.csv`

### Two-Way Clustering Robustness
As an additional exploratory sensitivity check, we recalculated standard errors for our preferred regression using two-way clustering by anomaly and calendar month, instead of clustering only by calendar month.

| Coefficient | Original p-value | Two-way clustered p-value |
|---|---:|---:|
| Post-sample | 0.00040 | 0.00133 |
| Additional post-publication | 0.88370 | 0.89020 |
| Total original-to-post | 0.01106 | 0.01078 |

Regression coefficients were unchanged.

The overall original-to-post decline remains statistically significant at the 5% level, while the additional post-publication effect remains statistically insignificant. This strengthens the robustness of our inference but does not establish a causal effect of publication.

Analysis: `full_sample_two_way_clustering.py`
Output: `outputs/full_sample_two_way_clustering.csv`

### Trading-Difficulty Research Question
We investigated the Tidy Finance Factor Library as a potential source of trading-difficulty measures.

Although 177 of our 209 anomalies had matching names, selected candidate portfolios produced substantially different monthly returns from our OpenAP portfolios. We therefore did not combine their estimated trading costs with our returns.

We have not directly tested whether harder-to-trade anomalies experience smaller profitability declines. Our hypothetical trading-cost scenarios address economic profitability, not the relationship between actual trading difficulty and anomaly persistence.

The investigation and limitations are documented in `specs_tried.md`.

## Reproducing Our Results
All final research and website files are on `main`. The commands below reproduce the outputs from the original OpenAP inputs when the data host is available.

### Step 1: Clone the Repository
```bash
git clone https://github.com/iciargorospe/FIN331_FinalProject.git
cd FIN331_FinalProject
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Complete Pipeline
```bash
python run_all.py
```

The pipeline runs 15 steps: it rebuilds the original five-anomaly prototype, constructs and analyzes the full 209-anomaly dataset, runs robustness checks, and generates `outputs/website_data.json` for the live website. `run_all.py` regenerates the final website data **after** the research outputs are built.

The full-sample analysis generates:

| Output | Description |
|---|---|
| `outputs/full_sample_analysis.csv` | Final 209-anomaly dataset, generated by `run_all.py` (not committed; compressed snapshot below) |
| `outputs/full_sample_summary.csv` | Anomaly-level descriptive statistics |
| `outputs/full_sample_tests.csv` | Individual tests and adjusted p-values |
| `outputs/full_sample_regression.csv` | Panel regression estimates |
| `outputs/full_sample_categories.csv` | Economic category comparisons |
| `outputs/full_sample_robustness.csv` | Equal-length robustness results |
| `outputs/full_sample_economic.csv` | Full-sample hypothetical trading-cost sensitivity |
| `outputs/full_sample_winsorized_regression.csv` | Winsorized panel-regression robustness |
| `outputs/full_sample_two_way_clustering.csv` | Two-way clustered regression sensitivity results |

### Offline Verification
We also commit a compressed snapshot of our analysis dataset at `outputs/full_sample_analysis.csv.gz`, constructed from OpenAP release `202610`.

After installing the dependencies, run:

```bash
python verify_offline.py
```

This restores the dataset in a temporary directory, reruns the eight downstream full-sample analyses, and compares their results with our committed output tables.

The script also independently recalculates Accruals' original-sample mean using a Python loop.

This verification does not require access to the Open Asset Pricing data host. The complete `run_all.py` pipeline still requires access to OpenAP to download its original inputs.

The pipeline also regenerates the original prototype outputs. The uncompressed `outputs/full_sample_analysis.csv` is recreated by a complete run, while the committed `.csv.gz` snapshot supports offline checks.

### Independent Full-Sample Check From Original Downloads
The complete `run_all.py` pipeline also runs `verify_full_sample_from_raw.py` after it builds the full-sample summary. This independent check downloads OpenAP original-paper long-short returns and metadata for BM, classifies months from the raw dates, and checks the original, gap, and post-period counts and mean returns against the saved full-sample results. It requires live OpenAP access and successfully passed the December 1, 2026 fresh-clone validation documented below.

### Independent Arithmetic Spot-Checks
In addition to reproducing our existing results, we developed a separate audit script to independently check selected calculations throughout the research pipeline.

To run these checks after installing dependencies:

```bash
python independent_hand_checks.py
```

The script verifies nine areas:
1. Dataset keys, period classifications, and regression indicators.
2. Original and post-publication average returns calculated directly from monthly observations.
3. An independently calculated Newey-West lag-12 standard error and p-value for Accruals.
4. Benjamini-Hochberg multiple-testing adjustments across 209 anomalies.
5. Economic category averages and anomaly counts.
6. Equal-length sample selection and average-return comparisons.
7. Hypothetical trading-cost deductions and profitability counts.
8. Winsorization thresholds and extreme-observation counts.
9. Regression coefficient totals and reported p-value calculations, including two-way clustering.

On November 25, 2026, all nine independent spot-checks passed.

These checks supplement our eight offline reproducibility comparisons. They provide independent arithmetic validation of selected results, but do not constitute an independent audit of the OpenAP source data or a complete re-estimation of every regression and covariance matrix.

### Final Reproducibility Validation — December 1, 2026

We cloned the `main` branch into a fresh Google Colab notebook and installed the pinned dependencies.

**Commit tested:** `15aa47f9fdaf9a3a5fcdce6a42276ee1ef7b9bca`

All verification commands completed successfully:

- `python run_all.py` - Complete 15-step pipeline, including the independent raw OpenAP Book-to-Market verification.
- `python verify_offline.py` - All eight downstream reproducibility checks passed.
- `python independent_hand_checks.py` - All nine independent arithmetic checks passed.

**Result:** The final analysis pipeline successfully reproduced from a fresh clone without manual code modifications.

### Historical Reproducibility Validation
The following results describe earlier checkpoint-branch validation runs. The final `main`-branch validation is documented above.

On November 20, 2026, we cloned the `checkpoint3-v1` branch in a fresh Google Colab environment, installed the pinned dependencies, and successfully executed the entire 12-step pipeline.

All six full-sample output files were generated, with the expected observation counts and findings.

We separately validated our full-sample significance-testing and sparse fixed-effects regression implementations against the original five-anomaly results.

On November 23, 2026, we also validated the complete Checkpoint 4 pipeline using a fresh clone of `checkpoint4-v1`. All 14 steps ran successfully, including the full-sample economic analysis and winsorized regression robustness check.

We separately ran `python verify_offline.py` using the committed compressed dataset. All seven downstream full-sample output tables matched their committed results, and an independent calculation confirmed Accruals' original-sample average monthly return of 0.686739% across 360 observations.

On November 25, 2026, we validated the updated 15-step pipeline using another fresh Google Colab clone of `checkpoint4-v1`. All 15 steps completed successfully, including the new two-way clustering robustness analysis.

We also expanded `verify_offline.py` to reproduce eight downstream full-sample output tables using the committed compressed dataset. All eight comparisons passed, and the independent Accruals hand calculation continued to match.

These checks support computational reproducibility of our reported analyses conditional on the downloaded dataset, but do not independently validate the source data or establish that publication caused changes in returns.

## Original Five-Anomaly Prototype
Our original proof of concept used five anomalies:
- Book-to-Market (`BM`)
- Industry IPO Activity (`IndIPO`)
- 12-Month Momentum (`Mom12m`)
- Accruals
- Asset Growth (`AssetGrowth`)

This prototype contained 4,454 anomaly-month observations, of which 3,524 were included in the three main comparison periods.

The historical prototype code and outputs (including the old `outputs/explorer_data.json`) remain in the repository to document the original proof of concept. The live website now presents the final full-sample analysis from `outputs/website_data.json`. The original `PROPOSAL.md` describes the prototype as planned at that time and is retained as a historical record.

The full-sample website is built with HTML, CSS, and JavaScript and reads `outputs/website_data.json`.

To prepare and preview the website locally, generate its data from the saved result files:

```bash
python3 prepare_data.py
python3 -m http.server 4173
```

Open `http://127.0.0.1:4173` in a browser. The preparation script writes `outputs/website_data.json` from saved CSV/GZIP outputs; it does not rerun or alter the underlying research methods.

The live website displays the complete 209-anomaly analysis, including interactive strategy exploration and downloadable result tables.

## Limitations
Our findings do not establish that academic publication caused changes in anomaly returns.

Important limitations include:

- Original-sample selection bias: published anomalies may look especially profitable in the historical samples used to discover them.
- Publication timing: we know publication years, not exact publication dates.
- Calendar-time conditions: market-wide changes may influence anomaly profitability.
- Portfolio construction differences: the OpenAP original-paper portfolios may use different construction methods across anomalies.
- Sample selection: our primary analysis includes only eligible Predictor signals.
- Multiple testing: our significance results depend on testing assumptions and the dependence among anomalies.
- Statistical approximation: our individual difference tests approximate the two separated periods as independent.
- Unequal sample lengths: we address this descriptively with an equal-length-window robustness check.
- Our hypothetical trading-cost scenarios now cover all 209 anomalies. However, they are assumed monthly deductions, not measured transaction costs. We have not incorporated actual anomaly-specific trading costs or directly tested the effect of trading difficulty on profitability persistence.
- Different weighting: descriptive results weight anomalies equally, while panel regressions use anomaly-month observations and fixed effects.

## Project Documentation
- `STATUS.md`: Chronological project progress across Checkpoints 1–4.
- `specs_tried.md`: Statistical specifications, decisions, results, and limitations.
- `PROPOSAL.md`: Original research proposal.
- `audits/`: Instructor audit materials and responses.

## Final Submission Status
- Final research and interactive website are merged into `main`.
- The final `main` branch passed a fresh-clone Google Colab pipeline run and all verification scripts on December 1, 2026 (tested commit `15aa47f9fdaf9a3a5fcdce6a42276ee1ef7b9bca`).
- An independent statistical/code review by Claude was completed on November 30, 2026, and its high- and medium-priority findings have been addressed.
- The final five-slide presentation, including speaker notes, is committed as [`FIN331_FinalPresentation.pptx`](FIN331_FinalPresentation.pptx). The editable [Google Slides deck](https://docs.google.com/presentation/d/1R6xyKjikb5Z06KBVvdPfuve0PYq_3NYxVwiu-ZpY7m0/edit) is also linked above.
- The project presentation/website link has been entered in the instructor's Google Sheet (confirmed by the team on December 1, 2026).

See `audits/final_requirements_review.md` for the requirements-focused review and remaining checks.

## Data Sources
- Open Asset Pricing: https://www.openassetpricing.com/
- OpenAP source code: https://github.com/OpenSourceAP/CrossSection
- Python package: https://pypi.org/project/openassetpricing/

Our research is a course project and should not be interpreted as investment advice.

