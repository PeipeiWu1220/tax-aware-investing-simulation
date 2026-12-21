"""Illustrative tax-loss scenario; not a tax calculator."""
from decimal import Decimal

D = Decimal

def compare(basis, proceeds, realized_gain, tax_rate):
    basis, proceeds, realized_gain, tax_rate = map(
        D, (basis, proceeds, realized_gain, tax_rate)
    )
    if min(basis, proceeds, realized_gain) < 0 or not D("0") <= tax_rate <= D("1"):
        raise ValueError("Amounts must be nonnegative and rate between 0 and 1")
    loss = max(basis - proceeds, D("0"))
    offset = min(loss, realized_gain)
    before = realized_gain * tax_rate
    after = (realized_gain - offset) * tax_rate
    return {
        "loss": loss,
        "offset": offset,
        "loss_not_modeled": loss - offset,
        "tax_before": before,
        "tax_after": after,
        "current_tax_difference": before - after,
    }

def main():
    # Fictional values: same-character gain and loss, one assumed rate.
    result = compare("10000", "8000", "5000", "0.15")
    print("Illustrative single-lot tax-loss scenario")
    print("Basis $10,000; proceeds $8,000; realized gain $5,000; rate 15%")
    for label, value in result.items():
        print(f"{label:>24}: ${value:,.2f}")

if __name__ == "__main__":
    main()
