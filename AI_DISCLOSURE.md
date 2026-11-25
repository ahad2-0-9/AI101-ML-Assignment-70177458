# AI Use Disclosure

## A1 — Breast Cancer Diagnosis, B1 — Fake Job Postings, C3 — Image Captioning

I used **Claude (Anthropic, Claude Code — Opus 5.5)** for: choosing tasks and models, setting up the Python environment and repository structure, generating the notebook code for A1, B1 and C3, fixing errors found while running them (e.g. the threshold-study table, choosing the best B1 model on the validation set instead of the test set, cleaning HTML entities from the B1 text), and drafting the Introduction, Analysis and Conclusion text in the notebooks from the results my notebooks produced.

The following parts were generated or substantially assisted by AI: all code cells of `A1_notebook.ipynb`, `B1_notebook.ipynb` and `C3_notebook.ipynb`; the markdown sections 1 (Introduction), 7 (Analysis) and 8 (Conclusion) of each notebook; `download_data.py`; the repository README structure. The C3 error categories were tagged with AI assistance from the 20 lowest-BLEU captions printed by the notebook.

A1 and B1 were executed on my laptop (Claude ran them through Claude Code on my machine) and I ran C3 myself on a Kaggle T4 GPU. I verified this content by reading every cell, checking that every number in the text matches the notebook output, reading each step against the course slides and the scikit-learn / TensorFlow documentation, and checking the C3 error tags against the printed captions.

All experiments, results and analysis in this report were produced and checked by me, and I take full responsibility for this work.

<!-- Reports: add one line here if you use AI while writing the reports (e.g. "polishing wording of the Introduction"). If not, write: "The reports themselves were written by me without AI assistance." -->
