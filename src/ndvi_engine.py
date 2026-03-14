import numpy as np
import os
from src.utils.logger import setup_logger

logger = setup_logger("NDVI_Engine")

class NDVIEngine:
    """
    Computes vegetation indices from spectral bands.
    """
    @staticmethod
    def calculate_ndvi(red: np.ndarray, nir: np.ndarray) -> np.ndarray:
        """
        Computes NDVI using formula: (NIR - RED) / (NIR + RED).
        Handles division by zero by using np.errstate.
        """
        logger.info("Computing NDVI...")
        
        # Ensure the inputs are float for calculation
        red = red.astype(np.float32)
        nir = nir.astype(np.float32)

        with np.errstate(divide='ignore', invalid='ignore'):
            ndvi = (nir - red) / (nir + red)
            
            # Replace NaNs (from 0/0) with 0 or -1 (no vegetation)
            ndvi = np.nan_to_num(ndvi, nan=-1.0, posinf=1.0, neginf=-1.0)
            
        logger.info(f"NDVI computation complete. Range: [{np.min(ndvi):.2f}, {np.max(ndvi):.2f}]")
        return ndvi
