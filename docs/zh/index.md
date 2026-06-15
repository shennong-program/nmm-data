# 天然药材数据集

本站用于整理和展示中药天然药材结构化开放数据。

## 当前数据集

仓库当前包含 `data/nmm-chinese-pharmacopoeia-2020.csv`，整理自 2020 年版《中国药典》一部药材和饮片目录，共 616 个条目。

每条记录包含：

| 字段 | 含义 |
| --- | --- |
| `chp_index` | 该条目在当前数据版本中的药典顺序，1 起始。 |
| `chinese_name` | 中文药材名。 |
| `latin_name` | 拉丁药名。 |
| `english_name` | 药典英文名。 |
| `source_type` | 来源类型：`plant`、`animal`、`mineral`、`fungal`、`algal` 或 `chemical`。 |

## 文档结构

中文文档放在 `docs/zh/`，英文文档放在 `docs/en/`。两个目录保持同构，后续维护时可以逐页对照。
