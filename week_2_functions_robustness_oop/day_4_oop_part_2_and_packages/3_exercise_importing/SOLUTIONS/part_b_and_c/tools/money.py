"""Money helpers."""


def format_sek(amount):
    """Format a number as a price, for example 1234.5 -> '1234.50 SEK'."""
    return f"{amount:.2f} SEK"
