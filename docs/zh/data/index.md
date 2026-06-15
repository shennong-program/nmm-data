# 名录说明

## 2020 年版《中国药典》天然药材名录

`data/nmm-chinese-pharmacopoeia-2020.csv` 包含 616 个结构化条目，来源于 2020 年版《中国药典》一部药材和饮片收载条目。

可以使用 `scripts/export_nmm.py` 按来源类型导出子集：

```bash
python3 scripts/export_nmm.py --source-type plant --output exports/plant.csv
python3 scripts/export_nmm.py --source-types plant,animal --output exports/plant-animal.xlsx
```

全部记录可在[药材名录](./table)中交互查看，并按来源类型筛选。
