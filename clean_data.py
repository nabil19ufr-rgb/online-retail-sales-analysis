"""
clean_data.py

Turns the raw file (raw_data.csv) into the cleaned file (cleaned_data.csv)
that every chart in this project is built from.

Run it from this folder:

    python clean_data.py

It only needs pandas:

    pip install pandas

The script prints how many rows it removes at each step, so you can see
exactly what the cleaning did.
"""

import pandas as pd

RAW_FILE = "raw_data.csv"
CLEAN_FILE = "cleaned_data.csv"

# Some "stock codes" in this file are not products. They are charges and
# vouchers that the shop also put through the till: postage, carriage, bank
# charges, an Amazon fee, samples, charity donations and gift vouchers.
# POSTAGE and DOTCOM POSTAGE are two of the biggest money lines in the whole
# file, so if we left them in they would sit at the top of any product
# ranking. We remove them here.
NON_PRODUCT_CODES = [
    "POST", "DOT", "C2", "M", "BANK CHARGES", "AMAZONFEE", "S", "PADS", "CRUK",
]


def main():
    # ------------------------------------------------------------------
    # 1. Read the raw file
    # ------------------------------------------------------------------
    # InvoiceNo and StockCode are read as text on purpose. InvoiceNo is text
    # because cancellations start with the letter C, and StockCode is text
    # because some codes end in a letter (85123A) while others are plain
    # numbers. If pandas guessed the type it could turn one of those columns
    # into numbers and lose information.
    df = pd.read_csv(RAW_FILE, dtype={"InvoiceNo": str, "StockCode": str})
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    print(f"Rows in the raw file:                 {len(df):,}")

    # ------------------------------------------------------------------
    # 2. Remove exact duplicate rows
    # ------------------------------------------------------------------
    # The same line appears more than once in a few thousand places. Keeping
    # them would count the same sale twice.
    before = len(df)
    df = df.drop_duplicates()
    print(f"Exact duplicate rows removed:         {before - len(df):,}")

    # ------------------------------------------------------------------
    # 3. Remove cancellations and returns
    # ------------------------------------------------------------------
    # An invoice number starting with C is a cancellation. The quantity on
    # those lines is negative. This project looks at money actually taken, so
    # cancellations are left out.
    before = len(df)
    df = df[~df["InvoiceNo"].str.upper().str.startswith("C")]
    print(f"Cancellation lines removed:           {before - len(df):,}")

    # ------------------------------------------------------------------
    # 4. Remove lines with no product description
    # ------------------------------------------------------------------
    before = len(df)
    df = df[df["Description"].notna()]
    print(f"Lines with no description removed:    {before - len(df):,}")

    # ------------------------------------------------------------------
    # 5. Keep only positive quantity and positive price
    # ------------------------------------------------------------------
    # Negative quantities that are not marked as cancellations are stock
    # adjustments, and a price of zero or less is a data error or a freebie.
    # Neither is a real sale.
    before = len(df)
    df = df[df["Quantity"] > 0]
    print(f"Lines with quantity <= 0 removed:     {before - len(df):,}")

    before = len(df)
    df = df[df["UnitPrice"] > 0]
    print(f"Lines with unit price <= 0 removed:   {before - len(df):,}")

    # ------------------------------------------------------------------
    # 6. Remove the non-product stock codes listed at the top of this file
    # ------------------------------------------------------------------
    before = len(df)
    df = df[~df["StockCode"].isin(NON_PRODUCT_CODES)]
    df = df[~df["StockCode"].str.lower().str.startswith("gift_0001")]
    print(f"Postage / fee / voucher lines removed:{before - len(df):,}")

    # ------------------------------------------------------------------
    # 7. Keep only lines with a known customer
    # ------------------------------------------------------------------
    # About a quarter of the raw lines have no CustomerID. They are still real
    # sales, but we cannot say who bought them, so they cannot be used for
    # anything customer related. We drop them and say so in the README, and
    # the README also says how much revenue this costs us.
    before = len(df)
    df = df[df["CustomerID"].notna()]
    print(f"Lines with no customer ID removed:    {before - len(df):,}")

    # ------------------------------------------------------------------
    # 8. Add the revenue column
    # ------------------------------------------------------------------
    # Revenue for one line = how many were bought x the price of one.
    # This is the column every chart adds up.
    df["Revenue"] = (df["Quantity"] * df["UnitPrice"]).round(2)

    # ------------------------------------------------------------------
    # 9. Tidy the types and add a month label
    # ------------------------------------------------------------------
    # CustomerID came in as a decimal (17850.0). It is a whole number.
    df["CustomerID"] = df["CustomerID"].astype(int)

    # The trend chart groups by month, so store the month as "2011-11".
    df["YearMonth"] = df["InvoiceDate"].dt.strftime("%Y-%m")

    # Product names have stray spaces at the ends.
    df["Description"] = df["Description"].str.strip()

    # ------------------------------------------------------------------
    # 10. Put the columns in a sensible order, sort, and save
    # ------------------------------------------------------------------
    df = df[
        [
            "InvoiceNo",
            "StockCode",
            "Description",
            "Quantity",
            "InvoiceDate",
            "UnitPrice",
            "Revenue",
            "CustomerID",
            "Country",
            "YearMonth",
        ]
    ]
    df = df.sort_values(["InvoiceDate", "InvoiceNo"]).reset_index(drop=True)
    df.to_csv(CLEAN_FILE, index=False)

    # ------------------------------------------------------------------
    # 11. Say what we ended up with
    # ------------------------------------------------------------------
    print("-" * 55)
    print(f"Rows in the cleaned file:             {len(df):,}")
    print(f"Orders (unique invoices):             {df['InvoiceNo'].nunique():,}")
    print(f"Customers:                            {df['CustomerID'].nunique():,}")
    print(f"Countries:                            {df['Country'].nunique():,}")
    print(f"Total revenue:                        {df['Revenue'].sum():,.2f} GBP")
    print(f"Date range:                           {df['InvoiceDate'].min():%Y-%m-%d}"
          f" to {df['InvoiceDate'].max():%Y-%m-%d}")
    print(f"Saved to {CLEAN_FILE}")


if __name__ == "__main__":
    main()
