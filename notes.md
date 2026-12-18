# Notes on the charts

One short paragraph per chart: what it shows, and why it matters.

---

## 1. Monthly revenue trend (`charts/01_monthly_revenue_trend.png`)

Revenue for each month from December 2010 to December 2011, in GBP thousands.
The year is not flat at all: the quiet months sit around GBP 450k (February 2011
is the lowest full month at GBP 442k), and then the line climbs through the
autumn to GBP 939k in September, GBP 1,002k in October and GBP 1,137k in
November. November alone is 13% up on October, and September to November
together make up 35% of the whole year's revenue. The last point, December
2011, is GBP 512k, but the file stops on 9 December, so that is nine days of
trading and not a collapse in sales.

Why it matters: this is a Christmas business. Almost all of its growth happens
in one quarter, so stock, staff and cash all have to be ready before September,
and any marketing push in January or February is working against the natural
rhythm of the year. It also means a single month's figures are never enough to
judge whether something worked; you have to compare the same month year on
year.

## 2. Revenue by country (`charts/02_revenue_by_country.png`)

The ten biggest countries by revenue, with every other country added together
at the bottom. The United Kingdom takes GBP 7,243k of the GBP 8,737k total,
which is 83% of all revenue. The next four are the Netherlands (GBP 284k),
Ireland (GBP 257k), Germany (GBP 205k) and France (GBP 184k), and all 27
remaining countries together only add up to GBP 244k. The top ten countries
account for 97% of the money.

Why it matters: the shop is effectively a UK business with a few overseas
regulars, not an international one. That is useful to know before anyone
proposes spending on overseas marketing: the export market is currently so
small that it would need to grow several times over before it moved the total.
It is also a warning about the rest of the analysis. With numbers this small,
the "Netherlands" bar is really a handful of wholesale customers, so a big
swing there is about one buyer, not about Dutch demand.

## 3. Distribution of order value (`charts/03_order_value_distribution.png`)

Every order in the year, counted by how much it was worth. The x axis is on a
log scale because order values run from a few pounds to over GBP 100,000. The
shape is a strong lump: the median order is GBP 302, 90% of orders are below
GBP 810, and only 12% of orders are under GBP 100. The average order is GBP 475,
which is well above the median, because a small number of very large orders pull
it up; the biggest single order in the year is GBP 168,470.

Why it matters: the "typical" customer here is not someone buying one small
gift, they are a trade buyer placing a few hundred pounds of stock. That changes
what a sensible offer looks like. It also shows why the average order value is a
bad single number to report: the 7% of orders over GBP 1,000 bring in 39% of
the revenue, so the business is really two businesses at once, and a decision
that suits one of them will hurt the other.

## 4. Orders per customer vs total spend (`charts/04_orders_vs_spend_per_customer.png`)

Each dot is one customer: how many separate orders they placed across the
horizontal axis, and how much they spent in total up the vertical axis, both on
log scales. The orange line joins the median spend for each number of orders,
and it rises steadily. A customer who orders once spends a median of GBP 256;
a customer who orders more than once spends a median of GBP 1,140, about four
and a half times as much. Two thirds of the 4,334 customers come back at least
once, and those repeat customers bring in 93% of all revenue. The top 20% of
customers account for 75% of it.

Why it matters: this is the strongest signal in the whole project. Getting an
existing customer to order a second time is worth far more than getting a new
one to order once, which points at retention work (follow-up emails, a reason
to come back next season) rather than pure acquisition. One honest caveat: part
of the relationship is mechanical, because someone who orders more times is
bound to spend more in total. The interesting part is the size of the jump, not
the fact that the line goes up.

## 5. Top 10 products by revenue (`charts/05_top_products_by_revenue.png`)

The ten products that made the most money, with postage, carriage and fees
removed. The top line, Paper Craft Little Birdie at GBP 168k, needs a warning
attached: it comes from a single order on 9 December 2011 (invoice 581483,
80,995 units), and that one order is 100% of the product's revenue for the year.
The second, Regency Cakestand 3 Tier at GBP 142k, is spread across many orders
and is a better picture of real demand. Even so, the whole top ten together is
only 9.7% of revenue, out of 3,659 different products sold.

Why it matters: no single product carries this shop. It sells a long tail of
small gift lines, so a product ranking is fragile and one big wholesale order
can put an item at the top of the chart without it being popular at all. This
chart is also where the cleaning step earns its place. In the raw file, DOTCOM
POSTAGE (GBP 206k) and POSTAGE (GBP 66k) would have been first and third, and a
student who skipped that step would be reporting postage as the shop's
best-selling product.
