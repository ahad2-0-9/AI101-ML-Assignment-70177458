# AI Use Disclosure

## A1 — Breast Cancer Diagnosis, B1 — Fake Job Postings, C3 — Image Captioning

I used **Claude (Anthropic, Claude Code — Opus 5.5)** for: choosing tasks and models, setting up the Python environment and repository structure, generating the notebook code for A1, B1 and C3, fixing errors found while running them (e.g. the threshold-study table, choosing the best B1 model on the validation set instead of the test set, cleaning HTML entities from the B1 text), and drafting the Introduction, Analysis and Conclusion text in the notebooks from the results my notebooks produced.

The following parts were generated or substantially assisted by AI: all code cells of `A1_notebook.ipynb`, `B1_notebook.ipynb` and `C3_notebook.ipynb`; the markdown sections 1 (Introduction), 7 (Analysis) and 8 (Conclusion) of each notebook; `download_data.py`; the repository README structure. The C3 error categories were tagged with AI assistance from the 20 lowest-BLEU captions printed by the notebook.

A1 and B1 were executed on my laptop (Claude ran them through Claude Code on my machine) and I ran C3 myself on a Kaggle T4 GPU. I verified this content by reading every cell, checking that every number in the text matches the notebook output, reading each step against the course slides and the scikit-learn / TensorFlow documentation, and checking the C3 error tags against the printed captions.

All experiments, results and analysis in this report were produced and checked by me, and I take full responsibility for this work.

## Bonus tasks — A2, A3, B2, B3, C1, C2

I used **Claude (Anthropic, Claude Code — Opus 5.5)** to generate the notebook code for all six bonus tasks, to download the A2/A3/B2/B3 datasets, to run A2, A3, B2 and B3 on my laptop through Claude Code, to fix problems found while running them (removing duplicate rows in A2/A3, standardising the target for the B2 SGD regressor, a float16 overflow in C2, measuring leaked rows in B2), and to draft the Introduction, Analysis and Conclusion sections of each notebook from the outputs. I ran C1 and C2 myself on Kaggle T4 GPUs. The C1 error types and the C2 hallucination count (13/20, judged on the article excerpts printed in the notebook) were assessed with AI assistance from the printed examples.

The following parts were generated or substantially assisted by AI: all code cells and sections 1, 7 and 8 of `A2_notebook.ipynb`, `A3_notebook.ipynb`, `B2_notebook.ipynb`, `B3_notebook.ipynb`, `C1_notebook.ipynb` and `C2_notebook.ipynb`.

I verified this content by reading every cell, checking that every number in the text matches the notebook output, and checking the C1 example translations and C2 summaries myself.

## Reports (all nine)

The nine reports (`<Task>/report/70177458_<Task>_Report.pdf`, source in `report/source/`) were written with AI assistance: Claude (Anthropic, Claude Code, Opus 5.5) produced the draft text and IEEE two-column layout from the results and figures of my notebooks. I reviewed every report, checked each number and figure against my notebook outputs, and approved the final versions. Each report also contains its own AI Use Disclosure section.
