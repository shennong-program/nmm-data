# Natural Materia Medica Dataset

This site documents structured open datasets for natural materia medica used in traditional Chinese medicine.

## Current Dataset

The repository currently contains `data/nmm-chinese-pharmacopoeia-2020.csv`, a curated index of 616 materia medica entries from the 2020 edition of the Chinese Pharmacopoeia.

Each record includes:

| Column | Meaning |
| --- | --- |
| `chp_index` | 1-based entry order in this dataset version. |
| `chinese_name` | Chinese medicinal material name. |
| `latin_name` | Latin pharmaceutical name. |
| `english_name` | Pharmacopoeial English name. |
| `source_type` | Source category: `plant`, `animal`, `mineral`, `fungal`, `algal`, or `chemical`. |

## Documentation Structure

English pages live under `docs/en/`. Chinese pages live under `docs/zh/` with the same structure, so updates can be managed side by side.
