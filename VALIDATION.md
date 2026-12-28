# MONARCH v1.0.0 verification

Run `python validate.py` at the repository root with Python 3. The following output was reproduced from the public tables.

```text
Winter 1269 records in 182 cells
Spring 2945 records in 489 cells
Summer 13782 records in 1160 cells
Autumn 9964 records in 1054 cells
```

The 27,960 contributor entries were matched to the archived occurrence licences and dataset keys. All 2,885 seasonal squares are wholly within the display extent. Per-season rates sum to 10,000 within floating-point precision. See [Methods](METHODS.md) for the projection, crop and exact bounds.

The release export passed the four-frame checks in ArcGIS Pro 3.5.3 Basic. The A2 PNG matched the approved enlarged edition pixel for pixel. The single-page PDF was rendered for visual inspection. A physical print proof remains outstanding.

## Source archive guide

The original Python scripts are preserved for inspection. Only validate.py is designed to run directly on this public package. The studio scripts assume local data, private staging paths and the ArcGIS Pro Python environment. They can write files and make network requests. Use a separate workspace.

- scripts/annual.py uses the helpers in fetch.py for the annual occurrence searches. The earlier pooled fetch trial was superseded. sources.py and metadata.py record provenance.
- analyse.py, verify.py, gis.py and maps.py cover filtering, checks, grids and preliminary comparisons. report.py records the historical preliminary assessment.
- scripts/arcgis contains the registration of source credits, layers, texture and layout work. build.py, render.py and enlarge.py are the production sequence. compose.py, draftSource.py and export.py are superseded development versions.
- scripts/release contains local checks, export and staging scripts. publish.py prepares tables locally. package.py assembles a **private** studio backup that must not be distributed.

The raw observations, source media, private project, original concept and standalone illustration assets are excluded. The frozen aggregate CSV supports independent remapping without downloading occurrence records.
