# Airfoil noise estimation

[Open the Python notebook](noise-estimation.ipynb). It compares a median baseline and a random forest on measured NASA wind-tunnel noise, with complete test settings held out. The notebook downloads the attributed UCI data and embeds charts of holdout error and prediction agreement.

Install `jupyterlab`, `numpy`, `'pandas>=2,<3'`, `'scikit-learn>=1.3,<2'` and `'matplotlib>=3.8,<4'` in a Python 3 environment. Open the notebook in JupyterLab or import it from GitHub in Google Colab and run all cells. Internet access is required for the CSV download.

All analysis cells ran in a fresh Python process, producing the embedded charts. Jupyter kernel and Colab execution were not verified.
