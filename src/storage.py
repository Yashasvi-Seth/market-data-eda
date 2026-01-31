# This file handles saving and loading of market data
# It saves raw data to data/raw and processed data to data/processed
import pandas as pd
import pathlib
import logging

# Setup logging (you control verbosity later) 
logging.basicConfig(level=logging.INFO)  # change to WARNING or DEBUG later
logger = logging.getLogger(__name__)

PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"

def save_raw_data(
        df: pd.DataFrame,
        filename: str,
        processed: bool = False
    ) -> None:
    # save raw market data to csv file
    try:
        RAW_DIR.mkdir(parents=True, exist_ok=True) # creates dir if not exists

        filepath = RAW_DIR / filename
        df.to_csv(filepath)

        logger.info(f"Data saved to {filepath}")

    except Exception as e:
        logger.error(f"Failed to save data to {filename}: {e}")

def load_raw_data(filename: str, processed: bool = False) -> pd.DataFrame:
    # load market data from csv file
    
    filepath = RAW_DIR / filename

    if not filepath.exists():
        logger.warning(f"No raw data found for {filename}")
        return pd.DataFrame()  # return empty DataFrame

    try:
        # using the date column as index
        df = pd.read_csv(filepath, index_col='Date', parse_dates=True)
        logger.info(f"Data loaded from {filepath}")
        df.index = pd.to_datetime(df.index) # ensure index is datetime
        df.index.name = 'Date' 

        return df
    
    except Exception as e:
        logger.error(f"Failed to load data from {filename}: {e}")
        return None
    
 