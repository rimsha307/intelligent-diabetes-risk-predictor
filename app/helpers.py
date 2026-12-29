def bmi_category(value: float) -> str:
    """Return a simple BMI category label."""
    if value <= 0:
        return "n/a"
    if value < 18.5:
        return "underweight"
    if value < 25:
        return "normal"
    if value < 30:
        return "overweight"
    return "obese"


def reading_row(name, value, unit, low, high, scale_max, labels):
    """Generate an HTML visual reading row."""

    if value < low:
        status = labels[0]
    elif value < high:
        status = labels[1]
    else:
        status = labels[2]

    def pct(x):
        return max(0.0, min(100.0, x / scale_max * 100))

    marker = pct(value)

    return (
        f'<div class="reading">'
        f'<div class="reading-head">'
        f'<span class="name">{name}</span>'
        f'<span class="val"><b>{value:g}</b> {unit}</span>'
        f'</div>'
        f'<div class="track">'
        f'<span style="width:{pct(low)}%"></span>'
        f'<span style="width:{pct(high) - pct(low)}%"></span>'
        f'<span style="width:{100 - pct(high)}%"></span>'
        f'</div>'
        f'<div class="marker-row">'
        f'<div class="marker" style="left:{marker}%"></div>'
        f'</div>'
        f'<div class="status">{status}</div>'
        f'</div>'
    )
