# PyScanPro

A Python tool to quickly analyze CSV and log/txt files — available in both CLI (Command-Line) and Streamlit Web UI.

## Features
- **CSV**: Row/column counts, column names, missing value detection, numeric stats
- **Log/TXT**: Counts of `ERROR`, `WARNING`, `INFO`, with file preview
- **Visuals**: Bar charts for CSV missing values & log severity counts
- **Modes**:  
  - CLI: `python main.py`  
  - Web: `streamlit run web_app.py`

## Install
```bash
git clone https://github.com/yourusername/PyScanPro.git
cd PyScanPro
pip install -r requirements.txt
