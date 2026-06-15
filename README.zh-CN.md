# 天然药材名录

[English](README.md)

本仓库提供可公开使用的中药天然药材结构化名录。

当前包含：

- `data/nmm-chinese-pharmacopoeia-2020.csv`  
  2020 年版《中国药典》一部药材和饮片收载条目中的 616 个条目，包含中文名、拉丁药名、英文名和来源类型。

## 数据字典

### `data/nmm-chinese-pharmacopoeia-2020.csv`

| 字段 | 含义 |
| --- | --- |
| `chp_index` | 该条目在当前数据版本对应《中国药典》药材和饮片收载条目中的顺序，1 起始。 |
| `chinese_name` | 中文药材名。 |
| `latin_name` | 拉丁药名。 |
| `english_name` | 药典英文名。 |
| `source_type` | 来源类型：`plant`、`animal`、`mineral`、`fungal`、`algal` 或 `chemical`。 |

## 导出子集

可以使用辅助脚本按一个或多个来源类型导出：

```bash
python3 scripts/export_nmm.py --source-type plant --output exports/plant.csv
python3 scripts/export_nmm.py --source-types plant,animal --output exports/plant-animal.xlsx
python3 scripts/export_nmm.py --source-types plant,chemical --output exports/plant-chemical.xlsx
python3 scripts/export_nmm.py --source-type 植物药 --output exports/plant.csv
```

查看可用来源类型：

```bash
python3 scripts/export_nmm.py --list-source-types
```

## 文档站

文档站使用 VitePress。双语页面按同构目录维护：

- `docs/en/`
- `docs/zh/`

本地启动：

```bash
pnpm install
pnpm docs:dev
```

构建静态站点：

```bash
pnpm docs:build
```

## 许可证

除非另有说明，本仓库中的数据和文档按 Creative Commons Attribution 4.0 International License (`CC BY 4.0`) 发布。详见 `LICENSE`。

## 免责声明

本数据由个人整理，可能存在错误或遗漏，仅供参考和研究使用，不保证准确性。
