# Satellite Crop Health Analyzer 🛰️🌾

A production-quality Python pipeline for analyzing satellite imagery to monitor crop health using NDVI (Normalized Difference Vegetation Index).

## Overview
This project ingests multi-spectral satellite imagery (Landsat 8/9 or Sentinel-2), processes spectral bands (Red and NIR), and computes the NDVI to assess vegetation vigor. It is designed with a modular architecture suitable for scaling into a full-scale geospatial AI platform.

## Features
- **Modular Architecture**: Separate modules for ingestion, preprocessing, computation, and visualization.
- **Efficient Processing**: Leverages `rasterio` and `numpy` for high-performance raster operations.
- **Automated Pipeline**: Complete CLI-driven workflow from raw bands to health maps.
- **Geographic Focus**: Pre-configured with a synthetic data generator for the **Ahmedabad** region.

## Project Structure
```text
.
├── data/
│   ├── raw/                # Source GeoTIFF bands
│   └── processed/          # Intermediate files
├── outputs/                # Final health maps and NDVI GeoTIFFs
├── src/
│   ├── utils/logger.py     # Centralized logging
│   ├── ingestion.py        # Rasterio-based band loading
│   ├── preprocessing.py    # Scaling and nodata handling
│   ├── ndvi_engine.py      # NDVI computation logic
│   └── visualization.py    # Matplotlib & Geotiff export
├── scripts/
│   └── generate_sample_data.py # Ahmedabad sample data generator
├── main.py                 # Pipeline entry point
└── requirements.txt        # Project dependencies
```

## Setup & Local Execution

### 1. Prerequisites
- Python 3.8+
- [Rasterio](https://rasterio.readthedocs.io/en/latest/) (requires GDAL)

### 2. Installation & Setup
It is recommended to use a virtual environment:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Run the Pipeline
Once the environment is active:
```bash
python main.py --generate-sample
```

To run on your own data:
```bash
python main.py --red path/to/red_band.tif --nir path/to/nir_band.tif
```

## Extending to AI-based Crop Health Monitoring
To evolve this into a real-world AI pipeline, consider these extensions:

1. **Temporal Analysis (Time-Series)**:
   - Use RNNs/LSTMs or Transformers to analyze NDVI changes over time to predict harvest yields.
2. **Crop Classification**:
   - Implement a Random Forest or CNN model to classify crop types (Wheat, Cotton, Rice) based on multi-spectral signatures.
3. **Anomaly Detection**:
   - Train an Autoencoder on "healthy" NDVI patterns to automatically flag regions affected by pests or water stress.
4. **Cloud Masking**:
   - Integrate AI-based cloud detection (like Fmask or Sen2Cor) to automatically filter out noisy data.
5. **Atmospheric Correction**:
   - Use deep learning to perform pixel-level atmospheric correction (Dark Object Subtraction evolved).

## Tech Stack
- **Python**: Core logic
- **Rasterio**: Geospatial data handling
- **NumPy**: Matrix computations
- **Matplotlib**: Visualization
- **GeoPandas**: (Optional) Shapefile/Vector data integration
