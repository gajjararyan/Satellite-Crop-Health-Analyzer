import rasterio
from rasterio.transform import from_origin
import numpy as np
import os

def create_sample_data(location: str = "ahmedabad"):
    """
    Generates synthetic Red and NIR GeoTIFFs for a given location.
    Ahmedabad: 23.02 N, 72.57 E
    Gandhinagar: 23.21 N, 72.63 E
    """
    data_dir = "data/raw"
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)

    # City coordinates
    coords = {
        "ahmedabad": (23.1, 72.4),
        "gandhinagar": (23.25, 72.60)
    }
    
    if location.lower() not in coords:
        print(f"Unknown location {location}, defaulting to Ahmedabad.")
        location = "ahmedabad"
        
    lat_start, lon_start = coords[location.lower()]

    # Image parameters
    width, height = 500, 500
    res = 0.0005  # Higher resolution for better map detail (~55m)
    
    transform = from_origin(lon_start, lat_start, res, res)
    
    # Base values
    red = np.random.randint(500, 1500, (height, width)).astype(np.uint16)
    nir = np.random.randint(2000, 4000, (height, width)).astype(np.uint16)
    
    # Add features based on location
    if location == "ahmedabad":
        # Simulate Sabarmati River
        river_x = np.arange(width)
        river_y = (width // 2) + 20 * np.sin(river_x / 50)
        for x in range(width):
            y = int(river_y[x])
            if 0 <= y < height:
                red[y-5:y+5, x] = 800
                nir[y-5:y+5, x] = 400
    else:
        # Simulate Gandhinagar's grid or greenery
        # Add a central park area
        red[200:300, 200:300] = 300
        nir[200:300, 200:300] = 9000

    # Add random "Crop Patches"
    for _ in range(15):
        cx, cy = np.random.randint(0, width), np.random.randint(0, height)
        radius = np.random.randint(20, 60)
        y, x = np.ogrid[-cy:height-cy, -cx:width-cx]
        mask = x*x + y*y <= radius*radius
        red[mask] = 400
        nir[mask] = 8500
        
    profile = {
        'driver': 'GTiff',
        'height': height,
        'width': width,
        'count': 1,
        'dtype': 'uint16',
        'crs': 'EPSG:4326',
        'transform': transform,
        'nodata': 0
    }

    red_path = os.path.join(data_dir, f"{location}_B4_red.tif")
    nir_path = os.path.join(data_dir, f"{location}_B8_nir.tif")

    with rasterio.open(red_path, 'w', **profile) as dst:
        dst.write(red, 1)
    
    with rasterio.open(nir_path, 'w', **profile) as dst:
        dst.write(nir, 1)

    print(f"Sample data for {location} generated in {data_dir}")
    return red_path, nir_path

if __name__ == "__main__":
    import sys
    loc = sys.argv[1] if len(sys.argv) > 1 else "ahmedabad"
    create_sample_data(loc)
