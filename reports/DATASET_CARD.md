# SmartSpec Dataset Card

## Kaggle source
- Dataset: [Smartphone Models Dataset](https://www.kaggle.com/datasets/abdurrahman22224/smartphone-new-data)
- Kaggle owner/slug: abdurrahman22224/smartphone-new-data
- File reported by the public mirror: smartphone_cleaned_v5.csv
- Public mirror preview: 980 rows and 25 columns
- Local download: obtained at runtime in Google Colab using the Kaggle API.
- Licence: the public mirror currently reports the licence as unknown. Check the live Kaggle dataset page and terms before redistribution or publication.

## Fields
The public preview lists brand_name, model, price, rating, has_5g, has_nfc, has_ir_blaster, processor_brand, num_cores, processor_speed, battery_capacity, fast_charging_available, fast_charging, ram_capacity, internal_memory, screen_size, refresh_rate, resolution, num_rear_cameras, num_front_cameras, os, primary_camera_rear, primary_camera_front, extended_memory_available and extended_upto.

## Target construction
The notebook converts price to numeric INR and creates project-defined categories:
- Budget: ≤ ₹10,000
- Mid-range: ₹10,001–₹20,000
- Upper-mid-range: ₹20,001–₹40,000
- Premium: > ₹40,000

Actual class counts are computed in Colab after data cleaning. Do not assume class counts from a different dataset or source snapshot.

## Feature exclusions and leakage
- price is used to create the target and is excluded from predictors.
- price_category is the target itself and is excluded from predictors.
- model is excluded as a model identifier.
- rating is excluded as a design choice because it may reflect popularity/post-purchase experience and may not be available for a new device.

## Known risks
- Historical listings may not represent current retail prices.
- Dataset collection may over-represent some brands or price segments.
- Missing specifications may not be randomly distributed.
- Brand and processor families can act as proxies for market positioning.
- Public availability does not automatically grant redistribution rights; verify the Kaggle licence.

## Provenance
The dataset is hosted on Kaggle. A public Hugging Face mirror exposes a 980-row preview and reports the same Kaggle source, but the mirror itself reports licence as unknown. The project's Colab notebook downloads directly from Kaggle rather than relying on the mirror.
