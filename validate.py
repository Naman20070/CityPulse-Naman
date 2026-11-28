def is_valid(row):
    """Reject negative values and rows with no station_id."""
    if not row.get("station_id"):
        return False
    return float(row["value"]) >= 0
