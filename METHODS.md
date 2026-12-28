# Methods, provenance and rights

## Selection

GBIF occurrence search API, 28 December 2026 UTC. Taxon key 5133088, including 1,079 records attributed to the nominate subspecies 7207515. Country codes CA, US and MX. Query each year from 2016 through 2025 with licence values CC0_1_0 and CC_BY_4_0. Use the frozen contributor identifiers for this edition, as the live index changes.

Of 319,572 indexed records, 284,945 carried NC terms. The remaining 34,627 unique records were screened in order for accepted identification, observational evidence of detection, valid month and year, captivity indicators, geographic flags, country containment, reported uncertainty and duplicates. Exclusions were 1 taxon, 217 evidence, 589 date, 100 potential captive, 62 geographic flags, 3,039 outside the mask, 2,374 uncertainty and 285 duplicates.

Use strict containment in Natural Earth 1:50m country polygons with lake holes. Intersect US land with 125°W–66°W and 24°N–50°N. This regional mask and generalised shorelines can omit valid observations. Require known uncertainty to be positive and at most 12.5 km. Retain 6,619 unknown uncertainties. Duplicate screening used repeated occurrence identifiers or matching observer, event time, coordinates and stage. Unknown wild status remains possible. The 27,960 records include 19,272 adults, 6,963 larvae, 772 pupae, 452 eggs and 501 unknown stages.

## Reconstruct the map

Use North America Albers Equal Area Conic (ESRI 102008), metres. For each row of monarch.csv create a square with lower left (50,000 × i, 50,000 × j) and sides of 50,000 m. Indices are floors of projected coordinates divided by 50,000. The field n counts observations. Divide n by the full seasonal count and multiply by 10,000 to reproduce per10k. December belongs to the following winter end year. The pooled panels include January–February 2016 and December 2025.

For positive values use thresholds 2, 5, 10 and 25, inclusive at each lower edge. Colours in ascending order are #F1B34F, #EC8A2B, #D46A25, #B54413 and #81260D. All frames use 1:40,000,000, zero rotation and bounds of −3,580,000 west, −3,020,000 south, 4,100,000 east and 3,500,000 north. The northern display is cropped from the original 4,696,250 m north limit. The analytical mask is unchanged. All 2,885 seasonal cell polygons are fully inside the frames.

The ten most reported cells hold 45.71% of winter records and 14.92% of summer records. The licence screen retains proportionally fewer Mexican records. Differences in observer access and reporting can affect every panel.

## Attribution and licence scope

The accompanying publishers.csv gives the seven dataset DOIs, counts, collection licences and citations. Join contributors.csv on datasetKey. The source of each credit is https://www.gbif.org/occurrence/ followed by gbifID. A leading spreadsheet escape apostrophe is not part of the credit. iNaturalistID identifies the original observation where applicable. Selection, reprojection, aggregation and seasonal scaling are modifications by Melanie van Enter.

9,866 records carry [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) and 18,094 carry [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Retain the creator and publisher credits, source identifiers, licence references and modification notice with reuse. No record licensed CC BY-NC is included.

The iNaturalist and izeltlabuak.hu collections have NC metadata. [GBIF processes individual occurrence grants](https://data-blog.gbif.org/post/gbif-occurrence-license-processing/). For iNaturalist, the archive identifies 9,835 CC0 and 18,045 BY records with unique observation IDs. [Publisher guidance](https://help.inaturalist.org/en/support/solutions/articles/151000175695) distinguishes data and media. [Observation 244163](https://www.izeltlabuak.hu/talalat/244163) credits Bata Róbert under BY 4.0 for the data and reserves image rights. No media were taken from either source. Aggregation does not waive licence conditions.

Country outlines and 1:10m administrative boundaries are [Natural Earth public-domain data](https://www.naturalearthdata.com/about/terms-of-use/). Source-data licences do not license the poster design or imply endorsement. No blanket reuse licence is granted for the artwork.

