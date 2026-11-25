# AI-101 ML Assignment — Three Data Modalities

| Field | Value |
|---|---|
| Name | TODO |
| Roll No. (SAP ID) | 70177458 |
| GitHub | [ahad2-0-9](https://github.com/ahad2-0-9) |
| Section | TODO |

## Graded tasks (one per pool)

| Pool | Task | Notebook | Report |
|---|---|---|---|
| A | A1 Breast Cancer Diagnosis | [A1_notebook.ipynb](A1_Breast_Cancer/A1_notebook.ipynb) | [report](A1_Breast_Cancer/report/) |
| B | B1 Fake Job Postings | [B1_notebook.ipynb](B1_Fake_Job_Postings/B1_notebook.ipynb) | [report](B1_Fake_Job_Postings/report/) |
| C | C3 Image Captioning | [C3_notebook.ipynb](C3_Image_Captioning/C3_notebook.ipynb) | [report](C3_Image_Captioning/report/) |

## Bonus tasks

A2, A3, B2, B3, C1, C2 — TODO

## How to run

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook
```

API keys: copy `.env.example` to `.env` and fill in your Kaggle (and optional Hugging Face) keys. `.env` is git-ignored. `python download_data.py B1` downloads Kaggle datasets using those keys.

- A1: runs locally (dataset ships with scikit-learn).
- B1: download the dataset first, see `B1_Fake_Job_Postings/data/README.md`.
- C3: run on a Kaggle GPU notebook, see `C3_Image_Captioning/data/README.md`.

Random seed: 42 everywhere.
