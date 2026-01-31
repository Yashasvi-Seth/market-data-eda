
import logging
import pandas as pd
import numpy as np

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def transform_data(
        df : pd.DataFrame,
        window : int  = 20
) -> pd.DataFrame:
    """
    Transforms the input DataFrame by adding moving average and standard deviation columns.

    Parameters
    ----------
    df : pd.DataFrame
        Input DataFrame containing at least a 'value' column.
    window : int, optional
        The window size for calculating moving average and standard deviation, by default 20.

    Returns
    -------
    pd.DataFrame
        Transformed DataFrame with additional columns for moving average and standard deviation.
    """
    
    logger.info("Starting Data Transformation")

    if df is None or df.empty:          # Check for empty DataFrame
        raise ValueError("Input DataFrame is empty or None")
    
    if "close" not in df.columns:       # Ensure 'close' column exists
        raise ValueError("DataFrame must contain a 'close' column")
    
    df = df.copy() # Work on a copy to avoid modifying the original DataFrame

    # daily returns
    df["returns"] = df["close"].pct_change() # Computes daily returns

    df["log_returns"] = np.log(df["close"]).diff() # Computes log returns
    
    df["rolling_mean"] = df["close"].rolling(window=window).mean() # Moving average
    df["rolling_std"] = df["close"].rolling(window=window).std()   # Moving standard deviation
    
    # Drop rows with NaNs caused by rolling
    df = df.dropna()

    logger.info("Data transformation completed")

    return df