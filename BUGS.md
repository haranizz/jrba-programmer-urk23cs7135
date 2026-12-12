
# Billing Bugs – Vaigai Parcel Service

The following six bugs were identified and fixed in billing.py. Each fix was tested using pytest and committed separately to GitHub.

| # | Function | What goes wrong | Cause in the code | Fix | How I found it |
|---|---|---|---|---|---|
| 1 | round_up_kg | Weight 2.3 kg returns 2 instead of 3 kg. | Used int() which removes the decimal part. | Replaced int() with math.ceil(). | Tested with 2.3 kg and compared the output with the expected value 3. |
| 2 | chargeable_weight | The smaller weight is selected instead of the higher weight. | Used min() instead of max(). | Replaced min() with max(). | Tested actual weight 2 kg and volumetric weight 4.8 kg. |
| 3 | parse_amount | Amounts containing commas, such as Rs 1,250, cause ValueError. | Commas were not removed before converting to an integer. | Removed commas using replace(",", ""). | Tested the input Rs 1,250 and observed the ValueError. |
| 4 | discount_percent | Exact discount thresholds do not receive the correct discount. | Used > instead of >=. | Changed the comparison to >=. | Tested amounts of Rs 20,000 and Rs 5,000. |
| 5 | add_line | Separate invoices share the same list of invoice lines. | Used a mutable default argument lines=[]. | Changed the default to None and created a new list when needed. | Called the function twice and checked whether both results shared the same list. |
| 6 | invoice_total | The first invoice line is excluded from the subtotal. | The loop started at index 1 instead of index 0. | Changed the loop to start from index 0. | Tested two invoice lines and compared the subtotal with the expected amount. |

## Testing Summary

All six billing fixes were verified using automated pytest tests. Separate Git commits were created for each fix, with commit messages beginning with "Fix:".
