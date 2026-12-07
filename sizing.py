def position_size(
    signal: float,
    vol: float,
    target_vol: float = 0.02,
    cap: int = 1000
) -> int:
    """Calculate volatility-scaled position size."""

    # Stay flat if volatility is zero or negative
    if vol <= 0:
        return 0

    # Clip signal to the range [-1, 1]
    signal = max(-1.0, min(1.0, signal))

    # Reduce exposure when volatility is high
    # Never increase exposure above the normal allocation
    scale = min(1.0, target_vol / vol)

    # Calculate position size and truncate to an integer
    return int(signal * cap * scale)
