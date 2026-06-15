#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "data" / "nmm-chinese-pharmacopoeia-2020.csv"

SOURCE_TYPE_ALIASES = {
    "plant": "plant",
    "plants": "plant",
    "植物": "plant",
    "植物药": "plant",
    "animal": "animal",
    "animals": "animal",
    "动物": "animal",
    "动物药": "animal",
    "mineral": "mineral",
    "minerals": "mineral",
    "矿物": "mineral",
    "矿物药": "mineral",
    "fungal": "fungal",
    "fungus": "fungal",
    "fungi": "fungal",
    "真菌": "fungal",
    "真菌药": "fungal",
    "algal": "algal",
    "algae": "algal",
    "藻类": "algal",
    "藻类药": "algal",
    "chemical": "chemical",
    "chemicals": "chemical",
    "compound": "chemical",
    "compounds": "chemical",
    "化学": "chemical",
    "化学物质": "chemical",
    "化合物": "chemical",
    "化学药": "chemical",
    "合成": "chemical",
    "合成药": "chemical",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Export selected NMM records by source type to CSV or XLSX.",
    )
    parser.add_argument(
        "--input",
        default=DEFAULT_INPUT,
        type=Path,
        help=f"Input CSV path. Default: {DEFAULT_INPUT.relative_to(ROOT)}",
    )
    parser.add_argument(
        "--source-type",
        "--source-types",
        action="append",
        default=[],
        dest="source_types",
        help=(
            "Source type to include. Repeat it or use comma-separated values. "
            "Examples: plant, animal, mineral, fungal, algal, chemical, "
            "植物药, 动物药, 化合物."
        ),
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Output path ending in .csv or .xlsx.",
    )
    parser.add_argument(
        "--list-source-types",
        action="store_true",
        help="Print available source_type values from the input CSV and exit.",
    )
    return parser.parse_args()


def normalize_source_types(values: list[str]) -> set[str]:
    normalized: set[str] = set()
    for value in values:
        for item in value.split(","):
            key = item.strip()
            if not key:
                continue
            normalized_value = SOURCE_TYPE_ALIASES.get(key.lower()) or SOURCE_TYPE_ALIASES.get(key)
            if not normalized_value:
                valid = ", ".join(sorted(set(SOURCE_TYPE_ALIASES.values())))
                raise SystemExit(f"Unknown source type: {key}. Valid values: {valid}")
            normalized.add(normalized_value)
    return normalized


def read_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames or [], list(reader)


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def column_name(index: int) -> str:
    name = ""
    while index:
        index, remainder = divmod(index - 1, 26)
        name = chr(65 + remainder) + name
    return name


def sheet_xml(fieldnames: list[str], rows: list[dict[str, str]]) -> str:
    all_rows = [{fieldname: fieldname for fieldname in fieldnames}, *rows]
    row_xml = []
    for row_number, row in enumerate(all_rows, start=1):
        cells = []
        for col_number, fieldname in enumerate(fieldnames, start=1):
            ref = f"{column_name(col_number)}{row_number}"
            value = escape(str(row.get(fieldname, "")))
            cells.append(f'<c r="{ref}" t="inlineStr"><is><t>{value}</t></is></c>')
        row_xml.append(f'<row r="{row_number}">{"".join(cells)}</row>')
    dimension = f"A1:{column_name(len(fieldnames))}{len(all_rows)}"
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        f'<dimension ref="{dimension}"/>'
        "<sheetViews><sheetView workbookViewId=\"0\"><pane ySplit=\"1\" topLeftCell=\"A2\" "
        'activePane="bottomLeft" state="frozen"/></sheetView></sheetViews>'
        f"<sheetData>{''.join(row_xml)}</sheetData>"
        "</worksheet>"
    )


def write_xlsx(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    files = {
        "[Content_Types].xml": (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            '<Override PartName="/xl/workbook.xml" '
            'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
            '<Override PartName="/xl/worksheets/sheet1.xml" '
            'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
            "</Types>"
        ),
        "_rels/.rels": (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" '
            'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" '
            'Target="xl/workbook.xml"/>'
            "</Relationships>"
        ),
        "xl/workbook.xml": (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            "<sheets><sheet name=\"NMM\" sheetId=\"1\" r:id=\"rId1\"/></sheets>"
            "</workbook>"
        ),
        "xl/_rels/workbook.xml.rels": (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" '
            'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" '
            'Target="worksheets/sheet1.xml"/>'
            "</Relationships>"
        ),
        "xl/worksheets/sheet1.xml": sheet_xml(fieldnames, rows),
    }
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for name, content in files.items():
            zf.writestr(name, content)


def main() -> int:
    args = parse_args()
    fieldnames, rows = read_rows(args.input)

    if args.list_source_types:
        for source_type in sorted({row["source_type"] for row in rows}):
            print(source_type)
        return 0

    source_types = normalize_source_types(args.source_types)
    if not source_types:
        raise SystemExit("Provide at least one --source-type, or use --list-source-types.")
    if not args.output:
        raise SystemExit("Provide --output with a path ending in .csv or .xlsx.")

    selected = [row for row in rows if row["source_type"] in source_types]
    suffix = args.output.suffix.lower()
    if suffix == ".csv":
        write_csv(args.output, fieldnames, selected)
    elif suffix == ".xlsx":
        write_xlsx(args.output, fieldnames, selected)
    else:
        raise SystemExit("Output path must end in .csv or .xlsx.")

    selected_types = ", ".join(sorted(source_types))
    print(f"Exported {len(selected)} rows ({selected_types}) to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
