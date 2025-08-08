import pandas as pd
from utils.logger import setup_logger

logger = setup_logger()

def analyze_csv(file):
    df = pd.read_csv(file)
    nrows, ncols = df.shape
    col_names = df.columns.tolist()
    missing_val = df.isnull().sum()
    
    results={
        "trows":nrows,
        "tcols":ncols,
        "colnames":col_names,
        "missing_values":missing_val
    }

    logger.info(f"Total rows = {nrows}, columns = {ncols}")
    logger.info(f"Column names = {col_names}")
    logger.info(f"Missing values = {missing_val}")

    return results
