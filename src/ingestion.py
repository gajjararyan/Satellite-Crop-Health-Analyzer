import rasterio
import numpy as np
import os
from src.utils.logger import setup_logger

logger = setup_logger("Ingestion")

class DataIngestor:
    """
    Handles the ingestion of satellite bands from GeoTIFF files.
    """
    @staticmethod
    def load_band(file_path: str) -> np.ndarray:
        """
        Loads a single band from a GeoTIFF.
        """
        if not os.path.exists(file_path):
            logger.error(f"Band file not found: {file_path}")
            raise FileNotFoundError(f"Missing band file: {file_path}")

        try:
            with rasterio.open(file_path) as src:
                band_data = src.read(1).astype(np.float32)
                logger.info(f"Successfully loaded band from {file_path} (Shape: {band_data.shape})")
                return band_data, src.profile
        except Exception as e:
            logger.error(f"Error loading band {file_path}: {e}")
            raise

    @staticmethod
    def validate_bands(red_band: np.ndarray, nir_band: np.ndarray):
        """
        Ensures Red and NIR bands have matching dimensions.
        """
        if red_band.shape != nir_band.shape:
            logger.error(f"Band shape mismatch! Red: {red_band.shape}, NIR: {nir_band.shape}")
            raise ValueError("Red and NIR bands must have the same spatial dimensions.")
        return True
