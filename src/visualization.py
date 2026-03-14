import matplotlib.pyplot as plt
import numpy as np
import os
from src.utils.logger import setup_logger

logger = setup_logger("Visualization")

class Visualizer:
    """
    Handles plotting and saving geospatial visualization maps.
    """
    @staticmethod
    def plot_ndvi(ndvi_data: np.ndarray, output_path: str, profile: dict = None, title: str = "NDVI Health Map", location_name: str = None):
        """
        Generates a colored NDVI map with Latitude/Longitude coordinates, a real-world basemap, 
        and clear city labels for identifying the region.
        """
        import contextily as cx
        
        logger.info(f"Generating high-quality NDVI plot for {location_name or 'Region'}: {output_path}")
        
        fig, ax = plt.subplots(figsize=(12, 10))
        
        extent = None
        xlabel, ylabel = "X (Pixels)", "Y (Pixels)"
        crs = "EPSG:4326"
        
        if profile and 'transform' in profile:
            transform = profile['transform']
            width, height = profile['width'], profile['height']
            crs = profile.get('crs', "EPSG:4326")
            
            # Compute Lat/Lon extent from transform
            left, top = transform * (0, 0)
            right, bottom = transform * (width, height)
            extent = [left, right, bottom, top]
            xlabel, ylabel = "Longitude", "Latitude"
            logger.info(f"Using geographic extent: {extent} and CRS: {crs}")

        # Plot NDVI with 60% transparency for better balance between data and basemap
        im = ax.imshow(ndvi_data, cmap='RdYlGn', vmin=-1.0, vmax=1.0, extent=extent, alpha=0.6)
        
        # Enhanced colorbar
        cbar = fig.colorbar(im, ax=ax, fraction=0.03, pad=0.04)
        cbar.set_label('NDVI (Vegetation Health Index)', fontsize=12, fontweight='bold')
        
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        
        # Add Basemap and Labels
        if extent:
            try:
                # LAYER 1: Base Satellite Imagery (Bottom)
                cx.add_basemap(ax, crs=crs, source=cx.providers.Esri.WorldImagery, zorder=0)
                
                # LAYER 2: Place Names and Landmarks (Top / Over the NDVI)
                # We add this with a higher zorder so labels are readable over the colored NDVI
                cx.add_basemap(ax, crs=crs, source=cx.providers.Esri.WorldReferenceOverlay, zorder=10)
                
                # Add a text label inside the map for the city/region name
                if location_name:
                    ax.text(0.05, 0.95, f"Region: {location_name}", 
                            transform=ax.transAxes, fontsize=14, fontweight='bold',
                            color='white', verticalalignment='top', zorder=15,
                            bbox=dict(boxstyle='round', facecolor='black', alpha=0.6))
                
                logger.info("Satellite imagery and detailed POI labels successfully added.")
            except Exception as e:
                logger.warning(f"Failed to add basemap or labels: {e}")
        
        # Set higher resolution for "Production Quality"
        plt.tight_layout()
        plt.savefig(output_path, dpi=500, bbox_inches='tight')
        plt.close()
        
        logger.info(f"Production-quality plot saved to {output_path}")

    @staticmethod
    def save_geotiff(data: np.ndarray, profile: dict, output_path: str):
        """
        Saves the processed NDVI array back to a GeoTIFF.
        """
        import rasterio
        
        logger.info(f"Saving GeoTIFF: {output_path}")
        
        # Update profile for NDVI (single float32 band)
        profile.update(
            dtype='float32',
            count=1,
            driver='GTiff'
        )
        
        with rasterio.open(output_path, 'w', **profile) as dst:
            dst.write(data, 1)
            
        logger.info(f"GeoTIFF saved successfully.")
