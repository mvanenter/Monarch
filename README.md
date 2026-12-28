# MONARCH
*A continent in four seasons*

**Melanie van Enter — Cartography, Spatial Analysis & Design**

![Four seasonal maps of monarch butterfly observations in North America](Monarch-web.png)

Winter records cluster along coastal California and the Gulf of Mexico. In summer the greatest concentrations appear around the Great Lakes and northeastern United States. Each map shows how the season’s recorded observations are distributed across Canada, the contiguous United States and Mexico.

**These maps show season-normalised observation concentrations. They do not measure butterfly abundance, correct for sampling effort or trace individual migration routes.** Blank areas contain no retained records and do not establish absence.

| Season | Months | Records | Occupied 50 km cells |
|---|---|---:|---:|
| Winter | Dec–Feb | 1,269 | 182 |
| Spring | Mar–May | 2,945 | 489 |
| Summer | Jun–Aug | 13,782 | 1,160 |
| Autumn | Sep–Nov | 9,964 | 1,054 |

## Explore the dataset

[Seasonal grid](data/monarch.csv) · [Source citations](data/publishers.csv) · [Contributor credits](data/contributors.csv) · [Methods and rights](METHODS.md)

Use Python 3 to run `python validate.py` from this directory. It checks totals, licences, normalisation and the full footprint of every mapped cell. The public files contain aggregate measurements and attribution identifiers. The source media and raw occurrence archives are excluded.

## Citation

Van Enter, M. MONARCH — A continent in four seasons. Version 1.0.0. Seasonal concentrations of *Danaus plexippus* observations, 2016–2025. Based on seven datasets accessed through GBIF on 28 December 2026 UTC. Please retain the linked publisher and contributor credits.

## Print notes

A2 portrait, 420 × 594 mm. The 300 dpi PNG is 4,961 × 7,016 pixels. The PDF is trim size with no additional bleed. Effective illustration resolutions are 217 ppi for the adult butterfly ornament and 241 ppi for the caterpillar ornament. The paper texture is 150 ppi. A physical proof and printer-specific colour check are outstanding.

The butterfly and milkweed illustrations were created with AI assistance. The maps use GIS geometry and measured records. The [US Fish and Wildlife Service](https://www.fws.gov/species/monarch-danaus-plexippus) documents the eastern autumn journey of up to about 4,800 km and the caterpillars’ reliance on milkweed.


## Downloads and verification

[Print PDF](print/Monarch-A2.pdf) · [300 dpi PNG](print/Monarch-A2.png) · [Web PNG](Monarch-web.png) · [Validation report](VALIDATION.md) · [Original scripts](scripts) · [SHA-256 checksums](SHA256SUMS)

Please keep the [contributor register](data/contributors.csv), [publisher citations](data/publishers.csv) and [licence notes](METHODS.md) with the maps. The artwork is presented as a portfolio work. No blanket licence is granted for the artwork.
