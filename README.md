# Online Retail Sales Analysis

## What this project is

One year of sales from a UK-based online gift shop, from 1 December 2010 to
9 December 2011. The shop sells all-occasion gifts, and many of its customers
are wholesalers rather than people buying a single item.

The question is simple: **where does the money actually come from?** The five
charts look at that five ways: by month, by country, by order size, by
customer, and by product.

The project is deliberately small. `clean_data.py` turns the raw download into a
clean table using pandas, and the five charts in `charts/` are built from that
clean table.

## Where the data comes from

| Item | Detail |
| --- | --- |
| Dataset | Online Retail |
| Source | UCI Machine Learning Repository, dataset 352 |
| Page | https://archive.ics.uci.edu/dataset/352/online+retail |
| File downloaded | `Online Retail.xlsx` (22.6 MB), the only data file on that page |
| Date downloaded | 18 December 2026 |
| Licence | Creative Commons Attribution 4.0 International (CC BY 4.0) |
| Licence link | https://creativecommons.org/licenses/by/4.0/ |
| Authors | Daqing Chen, Sai Laing Sain and Kun Guo, London South Bank University |

The data was collected by those authors for their paper "Data mining for the
online retail industry: A case study of RFM model-based customer segmentation
using data mining" (Journal of Database Marketing and Customer Strategy
Management, 2012). It holds every transaction the shop recorded in the period:
invoice number, product, quantity, price, date, customer and country.

`raw_data.csv` is that spreadsheet saved as a CSV file. No row, column or value
was edited by hand, so it is still the original data. The original is an Excel
file, which is awkward to work with in Python, so the only change is the file
format.

**What the licence means:** CC BY 4.0 lets you use, change and share this data,
including for commercial work, as long as you credit the source. If you publish
this project, keep the table above in the README. That table is the credit.

## Files in this folder

| File | What it is |
| --- | --- |
| `raw_data.csv` | The original data, 541,909 rows, as downloaded. Never edit this file. |
| `clean_data.py` | The cleaning script. Reads `raw_data.csv`, writes `cleaned_data.csv`. Every step is commented. |
| `cleaned_data.csv` | The cleaned table, 391,150 rows. This is what the charts are built from. |
| `charts/` | Five PNG charts. Each one carries its own title, axis labels and units, so it can be used on its own. |
| `notes.md` | One paragraph per chart: what it shows and why it matters. |
| `README.md` | This file. |
| `.gitignore` | Tells git to ignore Python cache files, virtual environments and OS clutter. The data and the charts are **not** ignored. |

## The columns

`raw_data.csv` has the eight original columns. `cleaned_data.csv` has those
eight plus two that the script adds.

| Column | Meaning | Type / unit |
| --- | --- | --- |
| `InvoiceNo` | Invoice number. If it starts with the letter **C** it is a cancellation. | text |
| `StockCode` | Product code. Some end in a letter, like `85123A`. | text |
| `Description` | Product name, as the shop typed it. | text |
| `Quantity` | How many units were on that line. | whole number |
| `InvoiceDate` | Date and time the invoice was created. | date and time |
| `UnitPrice` | Price for one unit. | GBP, pounds sterling |
| `CustomerID` | Customer number. Blank on about a quarter of the raw lines. | whole number |
| `Country` | The customer's country. | text |
| `Revenue` *(added)* | `Quantity` multiplied by `UnitPrice` for that line. This is the column every chart adds up. | GBP |
| `YearMonth` *(added)* | The month written as `2011-11`, so rows can be grouped by month. | text |

Each row is **one line on an invoice**, not one order. An order is all the rows
that share an `InvoiceNo`, and on average an order has about 21 lines.

## How to run it

You need Python 3 and pandas. Then, from this folder:

```bash
pip install pandas
python clean_data.py
```

It takes a few seconds and prints what it did, step by step. The last lines
should say:

```
Rows in the cleaned file:             391,150
Orders (unique invoices):             18,402
Customers:                            4,334
Total revenue:                        8,737,227.64 GBP
```

You do not need to run anything to look at the charts. They are already saved as
PNG files in `charts/`.

## What the cleaning removed

`clean_data.py` prints these numbers as it runs. This is what it removes and
why:

| Step | Rows removed |
| --- | --- |
| Exact duplicate rows (the same sale counted twice) | 5,268 |
| Cancellations and returns (invoice number starts with C) | 9,251 |
| Lines with no product description | 1,454 |
| Lines with a quantity of zero or less (stock adjustments) | 474 |
| Lines with a unit price of zero or less (errors, freebies) | 584 |
| Postage, carriage, bank charges, an Amazon fee, gift vouchers | 2,339 |
| Lines with no customer ID | 131,389 |
| **Left in the cleaned file** | **391,150** |

Two of those steps are worth explaining.

**Postage and fees.** The shop put postage and carriage through the till as if
they were products. `DOTCOM POSTAGE` is one of the biggest money lines in the
whole file, and `POSTAGE` is another. Left in, they would sit at the top of any
product ranking, which would be wrong. They are charges, not things the shop
sells.

**Missing customer IDs.** 131,389 lines, about a quarter of the file, have no
`CustomerID`. They are real sales, but nobody knows who made them, so they
cannot be used for anything customer related. Dropping them costs GBP 1.52
million, about 15% of the sales in the file. Everything in this project that
talks about customers (chart 4, and the customer numbers in `notes.md`) is
therefore about the 85% of sales that can be traced to a named customer. This is
stated plainly rather than quietly ignored.

## The five charts

| Chart | File |
| --- | --- |
| 1. Revenue by month, showing the Christmas peak | `charts/01_monthly_revenue_trend.png` |
| 2. Revenue by country, showing how UK-heavy the business is | `charts/02_revenue_by_country.png` |
| 3. The spread of order values (a distribution) | `charts/03_order_value_distribution.png` |
| 4. Orders per customer against total spend (a relationship) | `charts/04_orders_vs_spend_per_customer.png` |
| 5. The ten products that made the most money (a ranking) | `charts/05_top_products_by_revenue.png` |

`notes.md` explains what each chart shows and why it matters.

The charts were drawn with matplotlib straight from `cleaned_data.csv`. The PNG
files are what the project needs, so the chart script is not part of this
folder; only pandas is needed to run `clean_data.py`.

## Things to be careful about

- **One shop, one year, in pounds.** This is not a sample of the whole market,
  so the findings describe this business, not retail in general.
- **December 2011 is only nine days long.** The file stops on 9 December 2011,
  so that month looks weak on the trend chart but is simply unfinished.
- **Big wholesale orders move the numbers.** A single order can top a chart. The
  best product in chart 5 is one order of 80,995 units, and the biggest order in
  the year is worth GBP 168,470. Any average in this data is pulled up by a
  small number of very large buyers.
- **This is revenue, not profit.** There is no cost, margin or marketing spend
  in the data, so nothing here can say whether money was well spent, and no
  return on advertising can be calculated.
- **Cancellations are dropped.** The revenue figures are sales that were kept,
  not sales that were first placed.
- **Countries are the customer's address, not where the item was sold from.**
  The shop ships from the UK.

## Licence

The data is CC BY 4.0, from the UCI Machine Learning Repository, and the credit
is in the table at the top of this file. The code in `clean_data.py` is yours to
use, change and share.
