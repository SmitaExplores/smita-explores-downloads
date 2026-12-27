"""One sentence, two prices: "The code SAVE10 gives 10% off."
Run it with: python price_check.py
Change the numbers to match your own shop. The numbers here are examples."""

items, delivery, orders = 1000, 100, 5000

items_only = items * 0.9 + delivery          # 10% off the items only
everything = (items + delivery) * 0.9        # 10% off the items and the delivery
gap = items_only - everything

print(f"10% off the items only:      {items_only:,.2f}")
print(f"10% off items and delivery:  {everything:,.2f}")
print(f"Difference per order:        {gap:,.2f}")
print(f"Difference for {orders:,} orders: {gap * orders:,.2f}")

# The minimum order: is 1,000 checked before or after the discount?
minimum = 1000
print("\nItems    After 10% off   Minimum checked before   Minimum checked after")
for basket in (999, 1000, 1050, 1111, 1112):
    after = basket * 0.9
    print(f"{basket:<8} {after:<15.2f} {'allowed' if basket >= minimum else 'refused':<24} {'allowed' if after >= minimum else 'refused'}")
