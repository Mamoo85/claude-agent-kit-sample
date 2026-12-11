# Maple Street Bakery: Weekly Summary

Files read: orders_2026-12-01.csv, orders_2026-12-08.csv

## Total revenue
**$993.00**

How it was counted: qty x unit_price for each order. Order 1006 (negative qty) is included as recorded (-$6.50). Order 1010 (blank qty) is left out. Order 1011 is counted once.

## Top 3 items by quantity
1. Sourdough loaf: 81
2. Croissant: 68
3. Cinnamon roll: 40

## Revenue by channel
| Channel   | Revenue  |
|-----------|---------:|
| Counter   | $338.50  |
| Online    | $290.00  |
| Wholesale | $364.50  |

## Needs a human look
- orders_2026-12-01.csv, order 1006: qty is -2 (negative). Is it a return or a typo?
- orders_2026-12-08.csv, order 1010 (Baguette, counter): qty is blank, so its revenue is not counted.
- orders_2026-12-08.csv, order 1011: listed twice with identical rows. Counted once; confirm it is a duplicate.
