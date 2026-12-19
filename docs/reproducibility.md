# Reproducibility and operating instructions

- Python: 3.14.3.
- Training pins: requirements.txt. Streamlit application pins: app/requirements.txt. Keep both files unchanged to preserve the original verified environment.
- Install the original dependencies in a project virtual environment, then install the app dependencies using its pinned file. Run python -m pip check.
- Original source: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud. Obtain only through a permitted route and comply with applicable terms. Data, local audit receipts and serialized models are excluded from Git.
- Preserve the original frozen model and configuration; the model is not included in the public repository. A public clone by itself cannot produce predictions.
- Start the application from the project directory: python -m streamlit run app/app.py --server.address 127.0.0.1 --server.port 8501
- Test fabricated examples only. Do not send real financial data.
- Local verification URL is not externally reachable. Cloud hosting and model redistribution are not approved.
- Notebooks 01–07 describe historical development. Day 8 was conducted once. Do not rerun it to select or refine a model. Day 10 uses aggregate reports only.
- See [model card](model_card.md) and [local app guide](day9_application_guide.md).
