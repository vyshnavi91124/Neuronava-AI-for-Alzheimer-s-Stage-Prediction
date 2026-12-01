# Alzheimer's Prediction App — setup

Follow these steps on Windows PowerShell to create a virtual environment, install dependencies, register a Jupyter kernel, and run the Streamlit app.

1) Create and activate a venv (PowerShell):

```powershell
cd "C:\Users\MYPC\Desktop\alzhemiers"
python -m venv .venv
.\.venv\Scripts\Activate
```

2) Upgrade pip and install requirements:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

3) Register the virtual environment as a Jupyter kernel (optional for notebooks):

```powershell
python -m ipykernel install --user --name alz-venv --display-name "alz-venv"
```

4) Run the Streamlit app:

```powershell
streamlit run data\app.py
```

Notes:
- If you prefer Conda, install Miniconda/Anaconda and create an environment instead.
- If TensorFlow installation fails on CPU-only Windows, try a different TF version compatible with your Python.
