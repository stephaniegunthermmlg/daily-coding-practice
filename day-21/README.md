# Day 21: Best Time to Buy and Sell Stock

Scan the prices once, remembering the lowest price seen so far. At each later
price, the best possible profit from selling then is that price minus the
lowest earlier price; keep the largest such difference. If prices only fall,
the profit is zero.

Run:

```bash
python3 day-21/best_time_to_buy_and_sell_stock.py
```
