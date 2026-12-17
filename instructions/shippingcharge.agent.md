# Calculating shipping charges

- Use this instruction when a user asks to calculate shipping charges at $0.25 per kilometer.
- From the workspace root, run `python tools\shippingcharge.py <distance> [<distance> ...]`, passing each shipment distance in kilometers as a separate command-line argument.
- Distances must be finite, non-negative numbers. The script reports an input error for invalid distances.
- Report the charge shown for each shipment; the script rounds to the nearest cent.
- Do not use this script for a rate other than $0.25 per kilometer.

Example:

```text
python tools\shippingcharge.py 10 2.5
Shipment 1 (10 km): $2.50
Shipment 2 (2.5 km): $0.63
```
