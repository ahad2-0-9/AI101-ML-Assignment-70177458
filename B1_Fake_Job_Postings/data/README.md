# B1 data

Dataset: Real or Fake Job Posting Prediction (EMSCAD), Kaggle `shivamb/real-or-fake-fake-jobposting-prediction`.

Option 1 (browser): open https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction, click Download, unzip, put `fake_job_postings.csv` in this folder.

Option 2 (Kaggle API, needs your `kaggle.json` token in `C:\Users\<you>\.kaggle\`), run from the repo root:

```
kaggle datasets download -d shivamb/real-or-fake-fake-jobposting-prediction --unzip -p B1_Fake_Job_Postings/data/
```

The notebook expects `B1_Fake_Job_Postings/data/fake_job_postings.csv`. The CSV is git-ignored.
