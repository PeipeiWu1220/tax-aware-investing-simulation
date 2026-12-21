# Tax-aware investing: single-lot loss simulation

A small educational framework comparing current illustrative tax on a separately realized gain with and without selling one loss-making lot. All amounts are fictional; this is not tax or investment advice.

## Example

- Lot cost basis: $10,000; sale proceeds: $8,000; realized loss: $2,000.
- Separate realized gain: $5,000; assumed common tax rate: 15%.
- No loss sale: $5,000 x 15% = $750 estimated tax.
- Loss sale: ($5,000 - $2,000) x 15% = $450 estimated tax.
- Current-period tax difference: $300. The economic loss is still $2,000; the tax difference does not erase it.

## Method and assumptions

The model assumes a taxable account, one lot sold at a loss, an eligible separately realized gain of the same tax character, and one fixed rate. It calculates loss = max(basis - proceeds, 0), offset = min(loss, gain), and current tax difference = offset x rate. If there is no loss, the model assumes no sale. Loss beyond the modeled gain is reported as not modeled, not as necessarily unusable.

## Run

Requires Python 3 and only the standard library.

    python3 simulation.py
    python3 -m unittest -v

Edit the fictional inputs in main() to explore another scenario. Tests cover the example, a loss greater than the gain, no loss, and an invalid rate.

## Limitations

This is a simplified current-period comparison, not a tax return or portfolio optimizer. It does not check wash sales, replacement holdings, transaction costs, holding periods, different tax rates, state taxes, other income, carryforwards or future tax on a lower replacement basis. A current tax reduction can be a deferral rather than permanent savings. Actual outcomes depend on facts and jurisdiction; consult a qualified tax professional.

