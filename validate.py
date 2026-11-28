def is_valid(row):
    """Reject readings with a negative pollutant value."""
    return float(row["value"]) >= 0
