
import pandas as pd

def estimate_impact(ndvi_df, crop_gdf, forest_gdf):
    # Simulated calculation
    crop_loss_area = 1200  # in hectares
    forest_loss_area = 300  # in hectares
    carbon_release_tons = forest_loss_area * 2.1  # simplified CO2 model

    data = {
        "Impact Type": ["Crop Loss", "Forest Damage", "Estimated CO₂ Release"],
        "Value": [f"{crop_loss_area} ha", f"{forest_loss_area} ha", f"{carbon_release_tons} tons"]
    }
    return pd.DataFrame(data)
