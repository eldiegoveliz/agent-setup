---
name: quant-review
description: Audit portfolio models, financial backtests and quantitative experiments for reproducibility, leakage, overfitting and implementation errors.
---

Write down the claim, universe, horizon, metric, baseline and decision the result would change. Check material assumptions against primary research or original data. Cite the source and identify any mismatch in period, population or assumptions. Record data vintage and availability time, code revision, parameters, split dates, seeds and prior selection attempts.

Trace one observation by hand from raw input through signal, decision time, feasible fill, costs and realized return. Check time zones, revisions, delistings, survivorship, corporate actions, currency and annualization. Verify that features, preprocessing and tuning only use information available at each decision.

Compare with a simple investable baseline under the same constraints. Separate training, selection and untouched evaluation. If labels overlap, isolate the relevant windows. Report reuse of the holdout, selection bias, turnover, drawdowns and sensitivity to realistic costs, dates and regimes. Keep exploratory findings separate from out-of-sample evidence.

Check implementation independently with a small deterministic fixture, including missing values and boundary dates. Route large simulations to the designated compute host. Report the most consequential failure first, what reproduces it, what remains uncertain and which evidence would change the conclusion. A review does not authorize trades or deployment.
