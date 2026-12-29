# Excel Sales Dashboard

An interactive Excel dashboard that shows how close 141 sales executives came to a five-day sales target.

*Learning project: Excel dashboard with PivotTables, a slicer and a VBA macro.*

## What it practises

- Building PivotTables and charts from one table
- Filtering several PivotTables with one slicer
- Connecting checkboxes to a VBA macro

## Contents of `Dashboard1.xlsm`

| Sheet | Contents |
|---|---|
| `DashBoard` | Four PivotTables, four charts, a **Region** slicer and four checkboxes |
| `Raw Data` | 141 rows and 12 columns: employee code, name, region, sales for five days, total, target and target percentages |

The PivotTables show total sales (twice), the target hit percentage and the percentage still missing, each by sales executive.

The macro `SlicerConnection` connects each PivotTable to the Region slicer when its checkbox is ticked, and disconnects it when the box is cleared. One click can therefore filter one table or all four.

## Results

Calculated from the `Raw Data` sheet:

- The 141 executives have total sales of 38,945, an average of 276 each.
- Every target is 500, and nobody reached it. The best result is 389, which is 77.8% of the target.
- The data covers eight regions with 17 or 18 executives each.

## How to use it

1. Download `Dashboard1.xlsm` and open it in Microsoft Excel 2010 or newer.
2. Choose **Enable Content** if you want to use the checkboxes. You can read the macro first with **Alt + F11**. It only changes slicer connections in this workbook.
3. Tick the tables that the slicer should control, then choose a region.

Slicers and macros may not work in other programs, such as LibreOffice or Google Sheets.

## Limitations

- The data covers five days without calendar dates, so it cannot show monthly or seasonal trends.
- The source of the data was not recorded. The names look like example data, but this has not been confirmed.
- The currency or unit of the sales figures is not stated.
