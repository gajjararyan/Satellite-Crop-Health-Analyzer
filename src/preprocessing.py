import numpy as np
from src.utils.logger import setup_logger

logger = setup_logger("Preprocessing")

class Preprocessor:
    """
    Cleans and prepares raw satellite data for analysis.
    """
    @staticmethod
    def scale_data(data: np.ndarray, scale_factor: float = 10000.0) -> np.ndarray:
        """
        Scales Digital Number (DN) values to Reflectance (0-1 range).
        Commonly 10000 for Sentinel-2/Landsat-8 Level 2A products.
        """
        logger.info(f"Scaling data by divisor {scale_factor}...")
        return data / scale_factor

    @staticmethod
    def handle_nodata(data: np.ndarray, nodata_value: float = -9999.0) -> np.ndarray:
        """
        Replaces specific nodata values with NaN.
        """
        logger.info(f"Masking nodata values ({nodata_value})...")
        mask = (data == nodata_value)
        data[mask] = np.nan
        return data
