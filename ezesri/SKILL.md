---
name: ezesri
description: Extract data from Esri/ArcGIS REST API endpoints and export to GeoJSON, Shapefile, GeoPackage, GeoParquet, or other formats. Use when working with Esri Feature Services, ArcGIS MapServer/FeatureServer URLs, downloading GIS data, fetching layer metadata, or extracting spatial data from government GIS portals.
---

# ezesri: Extract Esri REST API Data

Extract geospatial data and metadata from Esri REST API endpoints using the `ezesri` Python library and CLI.

## Quick Start

### Python Library

```python
import ezesri

# Get metadata
metadata = ezesri.get_metadata(url)
summary = ezesri.summarize_metadata(metadata)

# Extract to GeoDataFrame
gdf = ezesri.extract_layer(url)

# With filters
gdf = ezesri.extract_layer(url, where="STATUS = 'ACTIVE'")
gdf = ezesri.extract_layer(url, bbox=[-118.5, 34.0, -118.0, 34.5])

# Bulk export all layers from a service
ezesri.bulk_export(service_url, output_dir, file_format="gpkg")
```

## Core Functions

### get_metadata(url)
Fetches raw metadata JSON for a layer.

**Example:**
```python
metadata = ezesri.get_metadata(
    "https://gis.countyofriverside.us/arcgis/rest/services/mmc/mmc_mSrvc_v12_prod/MapServer/8"
)
```

### summarize_metadata(metadata)
Returns human-readable summary of metadata.

**Example:**
```python
summary = ezesri.summarize_metadata(metadata)
print(summary)
```

### extract_layer(url, where=None, bbox=None, geometry=None, out_sr=None)
Extracts a layer to a GeoDataFrame with automatic pagination.

**Parameters:**
- `url`: Esri REST API endpoint URL
- `where`: SQL where clause (e.g., `"APN LIKE '750%'"`)
- `bbox`: Bounding box as `[xmin, ymin, xmax, ymax]` in WGS84
- `geometry`: Geometry object for spatial filter
- `out_sr`: Output spatial reference (defaults to 4326/WGS84)

**Returns:** GeoDataFrame

**Example:**
```python
# All features
gdf = ezesri.extract_layer(url)

# Filtered by attribute
gdf = ezesri.extract_layer(url, where="POPULATION > 10000")

# Filtered by bounding box (Los Angeles area)
gdf = ezesri.extract_layer(url, bbox=[-118.5, 33.9, -118.0, 34.2])
```

### bulk_export(service_url, output_dir, file_format="gpkg")
Downloads all layers from a MapServer or FeatureServer.

**Supported formats:** `gpkg`, `gdb`, `geoparquet`, `parquet`, `ndjson`

**Example:**
```python
ezesri.bulk_export(
    "https://services.arcgis.com/.../FeatureServer",
    "output/",
    file_format="gpkg"
)
```

## CLI Usage

### Fetch Metadata

```bash
# Human-readable summary
ezesri metadata "https://example.com/arcgis/rest/services/.../MapServer/0"

# Raw JSON
ezesri metadata <URL> --json
```

### Fetch Layer Data

```bash
# Export to GeoJSON
ezesri fetch <URL> --format geojson --out output.geojson

# Export to Shapefile
ezesri fetch <URL> --format shapefile --out output.shp

# Export to GeoPackage
ezesri fetch <URL> --format gpkg --out output.gpkg

# Export to GeoParquet
ezesri fetch <URL> --format geoparquet --out output.parquet

# With filters
ezesri fetch <URL> --where "STATUS = 'ACTIVE'" --out output.gpkg
ezesri fetch <URL> --bbox -118.5,33.9,-118.0,34.2 --out output.gpkg
```

**Available formats:** `geojson`, `shapefile`, `gpkg`, `gdb`, `geoparquet`, `parquet`, `ndjson`

### Bulk Fetch All Layers

```bash
# Download all layers from a service
ezesri bulk-fetch <SERVICE_URL> <OUTPUT_DIR> --format gpkg

# With parallelization and rate limiting
ezesri bulk-fetch <SERVICE_URL> <OUTPUT_DIR> --format geoparquet --workers 4 --rate 2
```

**Options:**
- `--workers N`: Number of parallel workers
- `--rate N`: Global rate limit (requests/second across all workers)

## Common Patterns

### Exploring a New Service

```python
import ezesri

# Start with metadata
url = "https://example.com/arcgis/rest/services/.../MapServer/0"
metadata = ezesri.get_metadata(url)
print(ezesri.summarize_metadata(metadata))

# Extract a sample (first 100 records)
gdf = ezesri.extract_layer(url)
print(gdf.head())
print(gdf.columns)
```

### Downloading Specific Areas

```python
# Define bounding box for area of interest (WGS84 coordinates)
bbox = [-118.5, 33.9, -118.0, 34.2]  # [xmin, ymin, xmax, ymax]

gdf = ezesri.extract_layer(url, bbox=bbox)
gdf.to_file("output.gpkg", driver="GPKG")
```

### Downloading with Attribute Filters

```python
# SQL-style where clause
gdf = ezesri.extract_layer(url, where="COUNTY = 'Los Angeles'")

# Multiple conditions
gdf = ezesri.extract_layer(url, where="POPULATION > 10000 AND STATE = 'CA'")
```

### Processing Multiple Layers

```python
# Get all layers from a service
service_url = "https://example.com/arcgis/rest/services/.../MapServer"
ezesri.bulk_export(service_url, "output/", file_format="gpkg")
```

## Finding Esri Services

### Public Data Directory

Browse 24,000+ public ArcGIS services at **[ezesri.com/directory](https://ezesri.com/directory)** covering:
- Administrative boundaries (parcels, zoning, jurisdictions)
- Elections data
- Crime statistics
- Infrastructure (roads, utilities)
- Environmental data
- Demographics and census data

### URL Patterns

Esri REST API endpoints typically follow these patterns:
- MapServer: `https://[domain]/arcgis/rest/services/[path]/MapServer/[layer_id]`
- FeatureServer: `https://[domain]/arcgis/rest/services/[path]/FeatureServer/[layer_id]`

## Troubleshooting

### Empty GeoDataFrame
Check if the layer has data:
```python
metadata = ezesri.get_metadata(url)
print(metadata.get('geometryType'))  # Should have geometry
```

### Slow Extraction
Use filters to reduce data volume:
```python
# Spatial filter
gdf = ezesri.extract_layer(url, bbox=your_bbox)

# Attribute filter
gdf = ezesri.extract_layer(url, where="OBJECTID <= 1000")
```

### Large Services
For services with many layers, use bulk export with parallel workers:
```bash
ezesri bulk-fetch <SERVICE_URL> <OUTPUT_DIR> --format geoparquet --workers 4 --rate 2
```

## Installation

```bash
pip install ezesri
```

For bulk operations with File Geodatabase support, install GDAL:
```bash
pip install ezesri[gdb]
```

## Additional Resources

- Web app (no installation): **[ezesri.com](https://ezesri.com)**
- Documentation: **[ezesri.com/docs](https://ezesri.com/docs)**
- Public data directory: **[ezesri.com/directory](https://ezesri.com/directory)**
