# SmartSpec Dataset Card

## Source
- Repository: https://github.com/abhinavflac/smartphone-specs-india
- File: data/processed/smartphones_cleaned.csv
- License stated by source repository: CC0-1.0
- Local project copy: dataset/raw/smartphones_cleaned.csv
- Source schema: 758 records and 29 columns

## Fields
The dataset includes brand and model, INR price, rating, processor, cores and clock speed, RAM, storage, 5G/connectivity flags, display dimensions and refresh rate, battery, charging, camera counts/resolutions, operating system, and memory-card support.

## Price target distribution using this project's initial bands
| Category | Price range | Records |
|---|---:|---:|
| Budget | Up to ₹10,000 | 131 |
| Mid-range | ₹10,001–₹20,000 | 277 |
| Upper-mid-range | ₹20,001–₹40,000 | 230 |
| Premium | Above ₹40,000 | 120 |
| **Total** | | **758** |

Observed source price range: ₹4,040 to ₹2,29,900.

## Important use notes
- These counts describe the source CSV using the current thresholds. The cleaning pipeline may remove invalid or duplicate rows, so the final training counts are generated at runtime.
- Price thresholds are project-defined and may be revised with a documented justification.
- Dataset values are a snapshot and are not live prices.
- Price is used only to create the target category and is excluded from model features.
- Confirm the upstream license and provenance if you redistribute the dataset independently.
