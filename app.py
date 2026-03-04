import streamlit as st
import geopandas as gpd
import pandas as pd
from utils.analysis import estimate_impact
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import io

st.set_page_config(page_title="Eco Impact Dashboard", layout="wide")
st.title("🌍 Eco Impact Dashboard – Flood & Environmental Risk Assessment")

st.markdown("This dashboard estimates environmental impact (crop loss, forest damage, CO₂ release) from flood-affected zones using geospatial and NDVI data.")

# Optional file upload
uploaded_file = st.file_uploader("Upload a Flood Area GeoJSON file (optional)", type=["geojson"])

if uploaded_file is not None:
    flood_gdf = gpd.read_file(uploaded_file)
    st.success("Custom flood zone uploaded.")
else:
    st.info("Using default sample flood area from local data folder.")
    flood_gdf = gpd.read_file("data/flood_area_sample.geojson")

# Load other static data
crop_gdf = gpd.read_file("data/crop_zones.geojson")
forest_gdf = gpd.read_file("data/forest_zones.geojson")
ndvi_df = pd.read_csv("data/ndvi_before_after.csv")

# Show map
st.subheader("🗺️ Flood Zone Map")
flood_gdf["latitude"] = flood_gdf.geometry.centroid.y
flood_gdf["longitude"] = flood_gdf.geometry.centroid.x
st.map(flood_gdf[["latitude", "longitude"]])

# Show uploaded flood data (optional)
with st.expander("🔍 View Flood Zone Attributes"):
    st.dataframe(flood_gdf.drop(columns="geometry"))

# Eco Impact Analysis
st.subheader("📊 Estimated Environmental Impact")
results = estimate_impact(ndvi_df, crop_gdf, forest_gdf)
st.dataframe(results)

# CSV download
st.download_button("⬇️ Download Eco Impact Report (CSV)", data=results.to_csv(index=False), file_name="eco_impact_report.csv")

# PDF generation function
def create_pdf(results_df):
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    x = 50
    y = height - 50

    c.setFont("Helvetica-Bold", 16)
    c.drawString(x, y, "Eco Impact Report")
    y -= 30
    c.setFont("Helvetica", 12)

    for idx, row in results_df.iterrows():
        line = f"{row['Impact Type']}: {row['Value']}"
        c.drawString(x, y, line)
        y -= 20

    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer

# PDF download button
pdf_buffer = create_pdf(results)
st.download_button("⬇️ Download Eco Impact Report (PDF)", data=pdf_buffer, file_name="eco_impact_report.pdf", mime="application/pdf")

