# This file is supposed to download data from Yahooo Finance
# Data from 2020 till present 
# this will be saved in the data/raw folder
import logging

from matplotlib import ticker
import yfinance as yf
import datetime
import pandas as pd
import pathlib


# Setup logging (you control verbosity later)
logging.basicConfig(level=logging.INFO)   # change to WARNING or DEBUG later
logger = logging.getLogger(__name__)
"""Download data from Yahoo Finance and save it to data/raw folder
    Args:
        ticker (str): Ticker symbol for the stock
        start (str | None, optional): Start date in 'YYYY-MM-DD' format.
            Defaults to 5 yrs back.
        end (str | None, optional): End date in 'YYYY-MM-DD' format.
            Defaults to today's date.
        progress (bool, optional): Show progress bar. Defaults to True. 
    Returns:
        DataFrame with columns: open, high, low, close, volume, adj_close
        or None if failed """
def get_data(
        ticker: str,
        start : str | None = None,
        end : str | None = None,
        progress: bool = True
) -> pd.DataFrame | None:

    try: # Default to last 5 years if no dates provided
        if start is None:
            start_dt = datetime.datetime(datetime.now().year - 5, 1, 1)
            start = start_dt.strftime('%Y-%m-%d')
        if end is None:
            end = datetime.datetime.now().strftime('%Y-%m-%d')
        
        # Log the fetching process
        logger.info(f"Fetching {ticker} from {start} to {end}")

        df = yf.download( 
            ticker,
            start=start,
            end=end,
            progress=progress,
            auto_adjust=True
        )

        if df.empty:  # check if dataframe is empty
            logger.warning(f"No data found for {ticker}")
            return None
        
        # Clean and standardize DataFrame
        if isinstance(df.columns, pd.MultiIndex):
            # drop the top level if MultiIndex
            df.columns = df.columns.droplevel(0)
        
        # Standardize column names
        df.columns = (
            df.columns.str.lower()
                        .str.replace(' ', '_')
        )

        # Keep only expected columns
        expected_cols = ['open', 'high', 'low', 'close', 'volume', 'adj_close']
        df = df[expected_cols]

        df.index = pd.to_datetime(df.index)
        df.index.name = 'date'
        df = df.sort_index()

        return df

    except Exception as e:
        logger.error(f"Failed {ticker}: {str(e)}")