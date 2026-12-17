"""Calculate shipping charges from command-line distances."""

import argparse
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


RATE_PER_KILOMETER = Decimal("0.25")
CENT = Decimal("0.01")


def parse_distance(value: str) -> Decimal:
    try:
        return Decimal(value)
    except InvalidOperation as error:
        raise argparse.ArgumentTypeError("must be a number") from error


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Calculate shipping charges at $0.25 per kilometer."
    )
    parser.add_argument(
        "distances",
        nargs="+",
        type=parse_distance,
        metavar="DISTANCE",
        help="shipping distance in kilometers; provide one or more distances",
    )
    args = parser.parse_args()

    for shipment_number, distance in enumerate(args.distances, start=1):
        if not distance.is_finite() or distance < 0:
            parser.error("distances must be finite, non-negative amounts")

        charge = (distance * RATE_PER_KILOMETER).quantize(
            CENT, rounding=ROUND_HALF_UP
        )
        print(f"Shipment {shipment_number} ({distance} km): ${charge:.2f}")


if __name__ == "__main__":
    main()
