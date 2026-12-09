# Generative AI Usage Log

The assignment requires disclosing any use of Generative AI in both the report and the code.
This file logs every use; the report's disclosure section should summarise it.

| Date | Tool | What it was used for | What we did with the output |
| --- | --- | --- | --- |
| 2026-10-26 | Claude (Anthropic), via Claude Code | Repository setup and the data-loading cells (3.1) of `diabetes_risk.ipynb` | Reviewed and ran it |
| 2026-10-26 | Claude (Anthropic), via Claude Code | Rewording our written dataset analysis (3.1) (the content and conclusions are ours), plus feedback on that analysis | Reviewed the rewording and the feedback |
| 2026-10-26 | Claude (Anthropic), via Claude Code | Scaffolding for 3.2 and 3.3 in `diabetes_risk.ipynb`: setup helpers (stratified split, preprocessing), partitioning checks, feature analysis (distributions, correlation, Kruskal-Wallis, ROC-AUC, PCA, LDA) |
| 2026-11-28 | Claude (Anthropic), via the Claude app | 3.4 in `diabetes_risk.ipynb`: shared helpers (scenarios A–D, confusion matrix and PL6 metrics, repeated runs), `drop` option in `make_preprocessor`, and the Minimum Distance Classifier (Euclidean and Mahalanobis) implemented by hand from the PL6 guide, with PL6-style plots; draft notes on the MDC results | Reviewed and ran it |
| 2026-11-28 | Claude (Anthropic), via the Claude app | 3.4 in `diabetes_risk.ipynb`: Gaussian Bayes classifier (full covariances, with and without priors) implemented by hand from the PL7 guide, with PL7-style plots and the Bayes error with the top-3 KW features; per-class sensitivity in the results; draft notes on the Bayes results | Reviewed and ran it |
| 2026-11-28 | Claude (Anthropic), via the Claude app | 3.4 in `diabetes_risk.ipynb`: kNN implemented by hand from the PL8 guide (cdist + majority vote), compared with scikit-learn, choice of k per scenario with PL8-style plots; draft notes on the kNN results | Reviewed and ran it |
| 2026-12-07 | Claude (Anthropic), via Claude Code | 3.4.6–3.4.8 in `diabetes_risk.ipynb` and `trees.ipynb`: Decision Trees, Random Forests and AdaBoost with scikit-learn, choice of the main hyperparameter per scenario (training/validation curves), 2D decision regions, a plotted tree, feature importances and the updated leaderboard; fix in the shared `class_metrics` (a class that is never predicted now counts as F1 = 0 instead of being skipped) | To review |
| 2026-12-08 | Claude (Anthropic), via Claude Code | 3.5 in `error_analysis.ipynb`: cross-validated predictions of the best pipelines, error types, patients that every classifier gets wrong, calibration of the Bayes posteriors and learning curve | To review |
| 2026-12-09 | Claude (Anthropic), via Claude Code | 3.5 in `results.ipynb`: final evaluation of the best pipelines on the test split (20 runs, mean ± std and median (IQR)), validation vs test figure, confusion matrix and ROC curves of the best pipeline, tables exported to LaTeX; LNCS skeleton of the report in `report/main.tex` (section structure and page budget, no written content) | To review |
| 2026-12-09 | Claude (Anthropic), via Claude Code | Drafts of the discussions for kNN, Decision Trees, Random Forests, AdaBoost (`diabetes_risk.ipynb`), the error analysis and the final results, in the style of our own discussions; the full text of `report/main.tex`, condensed from the notebook discussions | To review |
| 2026-12-09 | Claude (Anthropic), via Claude Code | Rebased the 3.5 notebooks on the new repository layout (`classificadores/`), added the linear and RBF SVMs to the 3.5 pipelines and re-ran them; drafted the SVM discussion in `diabetes_risk.ipynb` and the SVM subsection of the report, and updated the discussions and the report with the new results | To review |
| 2026-12-09 | Claude (Anthropic), via Claude Code; Gemini 4 Neon (Google), via Antigravity | Figure catalogue of all notebook plots; Gemini reviewed the report's wording, structure and where figures would help. Claude then added the report figures (`report_figures.ipynb`, the combined error-analysis figure), the majority-vote ensemble check, fixed the errors the review found and trimmed the report to 10 pages | To review |

## Notes

- The written discussion and conclusions in the notebooks and report are our own unless stated otherwise above.
