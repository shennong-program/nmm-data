# Natural Materia Medica Catalogue

[中文](README.zh-CN.md)

A structured open catalogue for natural materia medica used in traditional Chinese medicine.

This repository currently contains:

- `data/nmm-chinese-pharmacopoeia-2020.csv`  
  A curated catalogue of 616 materia medica entries from the 2020 edition of the Chinese Pharmacopoeia, with Chinese names, Latin pharmaceutical names, English names, and source type.

## Data Dictionary

### `data/nmm-chinese-pharmacopoeia-2020.csv`

| Column | Meaning |
| --- | --- |
| `chp_index` | 1-based entry order in the Chinese Pharmacopoeia materia medica list for this catalogue version. |
| `chinese_name` | Chinese medicinal material name. |
| `latin_name` | Latin pharmaceutical name. |
| `english_name` | Pharmacopoeial English name. |
| `source_type` | Curated source category: `plant`, `animal`, `mineral`, `fungal`, `algal`, or `chemical`. |

## Export Subsets

Use the helper script to export one or more source categories:

```bash
python3 scripts/export_nmm.py --source-type plant --output exports/plant.csv
python3 scripts/export_nmm.py --source-types plant,animal --output exports/plant-animal.xlsx
python3 scripts/export_nmm.py --source-types plant,chemical --output exports/plant-chemical.xlsx
python3 scripts/export_nmm.py --source-type 植物药 --output exports/plant.csv
```

To see available categories:

```bash
python3 scripts/export_nmm.py --list-source-types
```

## Documentation Site

The documentation site is built with VitePress. Source pages are kept in mirrored language folders:

- `docs/en/`
- `docs/zh/`

Run it locally:

```bash
pnpm install
pnpm docs:dev
```

Build the static site:

```bash
pnpm docs:build
```

## License

Unless otherwise noted, the data and documentation in this repository are released under the Creative Commons Attribution 4.0 International License (`CC BY 4.0`). See `LICENSE`.

## Disclaimer

This catalogue is personally curated and may contain errors or omissions. It is provided for reference and research use only, without any guarantee of accuracy.
