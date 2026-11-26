# AI-101 ML Assignment — Three Data Modalities

| Field | Value |
|---|---|
| Name | Ahad Ahmed |
| Roll No. (SAP ID) | 70177458 |
| GitHub | [ahad2-0-9](https://github.com/ahad2-0-9) |
| Section | B |

## Graded tasks (one per pool)

| Pool | Task | Notebook | Report |
|---|---|---|---|
| A | A1 Breast Cancer Diagnosis | [A1_notebook.ipynb](A1_Breast_Cancer/A1_notebook.ipynb) | [report](A1_Breast_Cancer/report/) |
| B | B1 Fake Job Postings | [B1_notebook.ipynb](B1_Fake_Job_Postings/B1_notebook.ipynb) | [report](B1_Fake_Job_Postings/report/) |
| C | C3 Image Captioning | [C3_notebook.ipynb](C3_Image_Captioning/C3_notebook.ipynb) | [report](C3_Image_Captioning/report/) |

## Bonus tasks (all nine tasks attempted)

| Pool | Task | Notebook | Report | Run on |
|---|---|---|---|---|
| A | A2 Concrete Compressive Strength | [A2_notebook.ipynb](A2_Concrete_Strength/A2_notebook.ipynb) | [report](A2_Concrete_Strength/report/) | laptop CPU |
| A | A3 Dry Bean Varieties | [A3_notebook.ipynb](A3_Dry_Bean/A3_notebook.ipynb) | [report](A3_Dry_Bean/report/) | laptop CPU |
| B | B2 Wine Review Scores | [B2_notebook.ipynb](B2_Wine_Reviews/B2_notebook.ipynb) | [report](B2_Wine_Reviews/report/) | laptop CPU |
| B | B3 Clothing Review Ratings | [B3_notebook.ipynb](B3_Clothing_Reviews/B3_notebook.ipynb) | [report](B3_Clothing_Reviews/report/) | laptop CPU |
| C | C1 English→Urdu Translation | [C1_notebook.ipynb](C1_English_Urdu_MT/C1_notebook.ipynb) | [report](C1_English_Urdu_MT/report/) | Kaggle GPU T4 |
| C | C2 News Summarisation (XSum) | [C2_notebook.ipynb](C2_XSum_Summarisation/C2_notebook.ipynb) | [report](C2_XSum_Summarisation/report/) | Kaggle GPU T4 |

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
- A2, A3: UCI downloads, see each task's `data/README.md`.
- B2, B3: `python download_data.py B2 B3` (Kaggle keys in `.env`).
- C1, C2: run on a Kaggle GPU notebook (GPU T4, Internet on); data downloads from Hugging Face automatically.

Random seed: 42 everywhere.
