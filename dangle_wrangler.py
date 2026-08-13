import argparse
import time
from datetime import datetime
from pathlib import Path

import geopandas as gpd

from geodshapes import geodshapes


def calculate_length(geom):
    geod_shapes = geodshapes.GeodShapes(geom)
    return geod_shapes.length


def process_shapefile(input_path, output_path):
    print(f"Reading: {input_path}")

    medial_axis = gpd.read_file(input_path)

    if medial_axis.empty:
        print("Input shapefile is empty. Exiting...")
        return

    print(f"Loaded {len(medial_axis)} features.")

    # Calculate geodesic length
    print("Calculating geodesic lengths...")

    medial_axis["length_m"] = (
        medial_axis.geometry.apply(calculate_length)
    )

    # Extract boundary points
    dangle_points = (
        medial_axis.boundary
        .reset_index(drop=True)
    )

    thresholds = [200, 300]

    for threshold in thresholds:

        print(
            f"Processing {threshold} meter threshold..."
        )

        # Select short features
        selected = medial_axis[
            medial_axis["length_m"] < threshold
        ].copy()

        selected = selected.reset_index(drop=True)

        selected.to_file(
            output_path
            / f"river_filt_{threshold}.shp"
        )

        # Find features intersecting dangling points
        intersects = medial_axis.geometry.apply(
            lambda geom: geom.intersects(
                dangle_points.unary_union
            )
        )

        sel = medial_axis[
            intersects
        ].copy()

        sel.to_file(
            output_path
            / f"river_filt_{threshold}_x_vertpoints.shp"
        )

        # Remove selected geometries
        if not sel.empty:
            difference_geometries = (
                medial_axis.geometry
                .difference(sel.geometry.unary_union)
            )

            medial_axis = gpd.GeoDataFrame(
                medial_axis,
                geometry=difference_geometries,
                crs=medial_axis.crs,
            )

    # Save final cleaned features
    final_output = (
        output_path / "RiverHeights_clean.shp"
    )

    medial_axis.to_file(final_output)

    print()
    print("Processing complete.")
    print(f"Output: {final_output}")


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Process river medial-axis shapefiles "
            "using geodesic length and dangling "
            "point filtering."
        )
    )

    parser.add_argument(
        "input_path",
        type=Path,
        help="Path to the input shapefile.",
    )

    parser.add_argument(
        "output_path",
        type=Path,
        help="Directory for processed shapefiles.",
    )

    args = parser.parse_args()

    if not args.input_path.is_file():
        parser.error(
            f"Input file does not exist: "
            f"{args.input_path}"
        )

    args.output_path.mkdir(
        parents=True,
        exist_ok=True,
    )

    process_shapefile(
        args.input_path,
        args.output_path,
    )


if __name__ == "__main__":

    print("River Heights processing starting...")
    start_time = time.time()

    start_datetime = datetime.now()

    print(f"Start time: {start_datetime}")

    main()

    end_datetime = datetime.now()
    elapsed = (time.time() - start_time) / 60

    print()
    print("Done.")
    print(f"End time: {end_datetime}")
    print(
        f"Total processing time: "
        f"{elapsed:.2f} minutes."
    )