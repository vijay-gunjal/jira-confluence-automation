"""Calculate sales tax for merchandise bills provided on the command line."""

import argparse
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


TAX_RATE = Decimal("0.07")
CENT = Decimal("0.01")


def parse_price(value: str) -> Decimal:
    try:
        return Decimal(value)
    except InvalidOperation as error:
        raise argparse.ArgumentTypeError("must be a number") from error


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Calculate 7% sales tax for one or more merchandise bills."
    )
    parser.add_argument(
        "prices",
        nargs="+",
        type=parse_price,
        metavar="PRICE",
        help="bill price; provide one or more prices",
    )
    args = parser.parse_args()

    for bill_number, price in enumerate(args.prices, start=1):
        if not price.is_finite() or price < 0:
            parser.error("prices must be finite, non-negative amounts")

        tax = (price * TAX_RATE).quantize(CENT, rounding=ROUND_HALF_UP)
        print(f"Bill {bill_number} (${price:.2f}): tax ${tax:.2f}")


if __name__ == "__main__":
    main()
