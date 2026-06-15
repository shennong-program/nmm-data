# Dataset

## Chinese Pharmacopoeia 2020 NMM Index

`data/nmm-chinese-pharmacopoeia-2020.csv` contains 616 structured entries from the materia medica list of the 2020 edition of the Chinese Pharmacopoeia.

The dataset can be filtered by source type with `scripts/export_nmm.py`:

```bash
python3 scripts/export_nmm.py --source-type plant --output exports/plant.csv
python3 scripts/export_nmm.py --source-types plant,animal --output exports/plant-animal.xlsx
```

See the [records table](./table) for an interactive rendering of all records with source-type filters.
