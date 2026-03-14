import utils.http_session
import utils.transport
import utils.session
import os
import argparse
from src.ingestion import DataIngestor
from src.preprocessing import Preprocessor
from src.ndvi_engine import NDVIEngine
from src.visualization import Visualizer
from src.utils.logger import setup_logger

logger = setup_logger("MainPipeline")

def run_pipeline(red_band_path: str, nir_band_path: str, output_dir: str, location_name: str = "Region"):
    """
    Executes the full NDVI processing pipeline.
    """
    logger.info(f"Starting Satellite Crop Health Monitoring Pipeline for {location_name}...")

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # 1. Ingestion
    red_data, profile = DataIngestor.load_band(red_band_path)
    nir_data, _ = DataIngestor.load_band(nir_band_path)
    DataIngestor.validate_bands(red_data, nir_data)

    # 2. Preprocessing (Scaling reflectances)
    red_scaled = Preprocessor.scale_data(red_data, 10000.0)
    nir_scaled = Preprocessor.scale_data(nir_data, 10000.0)

    # 3. NDVI Computation
    ndvi = NDVIEngine.calculate_ndvi(red_scaled, nir_scaled)

    # 4. Visualization & Export
    clean_loc = location_name.lower().replace(" ", "_")
    map_output = os.path.join(output_dir, f"{clean_loc}_ndvi_health_map.png")
    tiff_output = os.path.join(output_dir, f"{clean_loc}_ndvi.tif")
    
    Visualizer.plot_ndvi(ndvi, map_output, profile=profile, title=f"Crop Health Map - {location_name}", location_name=location_name)
    Visualizer.save_geotiff(ndvi, profile, tiff_output)

    logger.info("Pipeline execution completed successfully.")
    print(f"\n--- SUCCESS ---")
    print(f"Health Map: {map_output}")
    print(f"NDVI GeoTIFF: {tiff_output}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Satellite Crop Health Analyzer")
    parser.add_argument("--red", type=str, help="Path to Red band GeoTIFF")
    parser.add_argument("--nir", type=str, help="Path to NIR band GeoTIFF")
    parser.add_argument("--output", type=str, default="outputs", help="Output directory")
    parser.add_argument("--location", type=str, default="ahmedabad", help="Location name (for sample generation or labeling)")
    parser.add_argument("--generate-sample", action="store_true", help="Generate sample data for specified location")

    args = parser.parse_args()

    # Auto-generate sample if requested or if paths are missing
    if args.generate_sample or (not args.red or not args.nir):
        logger.info(f"Using location: {args.location}")
        from scripts.generate_sample_data import create_sample_data
        red_p, nir_p = create_sample_data(args.location)
        args.red = red_p
        args.nir = nir_p

    run_pipeline(args.red, args.nir, args.output, location_name=args.location.capitalize())
