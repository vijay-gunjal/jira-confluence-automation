# Calculating merchandise sales tax

- Use this instruction when a user asks to calculate 7% sales tax on one or more merchandise bills.
- From the workspace root, run `python tools\backlogcreation.py <price> [<price> ...]`, passing each bill price as a separate command-line argument.
- Prices must be finite, non-negative numbers. The script reports an input error for invalid prices.
- Report the tax shown for each bill; the script rounds tax to the nearest cent and does not calculate the bill total including tax.
- Do not use this script for a tax rate other than 7%.

Example:

```text
python tools\backlogcreation.py 19.99 42.50
Bill 1 ($19.99): tax $1.40
Bill 2 ($42.50): tax $2.98
```
