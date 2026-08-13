# Dangle Wrangler

## Dangle Wrangler Processing Tool

Dangle Wrangler is a geospatial processing tool designed to clean **midline waterway vectors** by identifying and removing unnecessary dangling features.

The tool uses geodesic feature lengths and dangling-point intersections to identify short, unnecessary waterway segments and produce a cleaned river network.

## Purpose

Waterway centerline and medial-axis datasets can contain short dangling segments that are unnecessary for downstream processing and analysis.

Dangle Wrangler processes these features by:

1. Reading the input waterway vector dataset.
2. Calculating the geodesic length of each feature.
3. Identifying short features using configurable processing thresholds.
4. Evaluating dangling points and their intersections with the waterway network.
5. Removing unnecessary dangling features.
6. Writing intermediate filtered datasets.
7. Producing a final cleaned waterway dataset.

## Processing

The current workflow evaluates features using two length thresholds:

* 200 meters
* 300 meters

Intermediate outputs are generated for each threshold to make the processing results available for inspection.

The final cleaned dataset is written as:

```text
RiverHeights_clean.shp
```

## Input

The tool accepts a vector dataset containing waterway medial-axis or centerline geometries.

Common supported formats include:

* Shapefile
* GeoPackage
* GeoJSON
* Other formats supported by GeoPandas/Fiona

Example:

```bash
RiverHeights.shp
```

## Output

The tool generates the following outputs:

```text
river_filt_200.shp
river_filt_200_x_vertpoints.shp

river_filt_300.shp
river_filt_300_x_vertpoints.shp

RiverHeights_clean.shp
```

### Output Descriptions

| Output                            | Description                                                                             |
| --------------------------------- | --------------------------------------------------------------------------------------- |
| `river_filt_200.shp`              | Features shorter than 200 meters                                                        |
| `river_filt_200_x_vertpoints.shp` | Features associated with dangling-point intersections during the 200 m processing stage |
| `river_filt_300.shp`              | Features shorter than 300 meters                                                        |
| `river_filt_300_x_vertpoints.shp` | Features associated with dangling-point intersections during the 300 m processing stage |
| `RiverHeights_clean.shp`          | Final cleaned waterway dataset                                                          |

## Requirements

The Python workflow uses:

* Python 3.8+
* GeoPandas
* Shapely
* PyProj
* Fiona
* `geodshapes`

`geodshapes` is an internal geospatial utility used to calculate geodesic feature lengths.

## Installation

Create a Python virtual environment:

```bash
python3 -m venv river-heights
```

Activate it:

```bash
source river-heights/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

The `geodshapes` package must also be available in the Python environment.

## Usage

The basic command is:

```bash
python dangle_wrangler.py \
    /data/input/RiverHeights.shp \
    /data/output
```

The first argument is the input waterway dataset.

The second argument is the directory where the processed datasets will be written.

## Apptainer

Dangle Wrangler can be run as a self-contained Apptainer/Singularity container.

Build the container:

```bash
sudo apptainer build dangle_wrangler.sif dangle_wrangler.def
```

Test the container:

```bash
apptainer test dangle_wrangler.sif
```

Run the workflow:

```bash
apptainer run \
    dangle_wrangler.sif \
    /data/input/RiverHeights.shp \
    /data/output
```

The container includes the `geodshapes` package, so the workflow does not depend on the original internal filesystem path.

## Container Structure

```text
river-heights/
├── dangle_wrangler.py
├── dangle_wrangler.def
├── geodshapes/
│   ├── __init__.py
│   └── geodshapes.py
├── requirements.txt
└── README.md
```

The generated `.sif` file should not be committed to Git:

```text
*.sif
*.sqsh
*.img
```

## Workflow

```text
Input Waterway Vectors
          │
          ▼
 Calculate Geodesic Lengths
          │
          ▼
 Identify Short Features
          │
          ▼
 Evaluate Dangling Points
          │
          ▼
 Remove Unnecessary Dangles
          │
          ▼
 Cleaned Waterway Vectors
```

## Use Cases

Dangle Wrangler can be used as a preprocessing step for waterway and hydrographic datasets where unnecessary dangling centerline features can interfere with downstream analysis.

Potential applications include:

* Hydrographic network cleanup
* DEM hydro-enforcement workflows
* Waterway network preparation
* Stream network analysis
* Automated geospatial preprocessing
* Large-scale hydrographic data production

## Version History

### v0.1

Initial Dangle Wrangler processing workflow.

* Geodesic length calculation
* 200 m feature filtering
* 300 m feature filtering
* Dangling-point processing
* Intermediate output generation
* Final cleaned waterway dataset
* Apptainer container support

## Author

Domnique Merricks

## License

Add the appropriate project license here.
