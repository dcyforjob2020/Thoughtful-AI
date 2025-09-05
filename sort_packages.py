def sort(width: float, height: float, length: float, mass: float) -> str:
    """
    Decide the stack for a package.

    Bulky: volume >= 1_000_000 cm^3 OR any dimension >= 150 cm.
    Heavy: mass >= 20 kg.

    Returns: "STANDARD", "SPECIAL", or "REJECTED".
    """
    if any(x < 0 for x in (width, height, length, mass)):
        raise ValueError("Dimensions and mass must be non-negative.")

    volume = width * height * length
    bulky = volume >= 1_000_000 or max(width, height, length) >= 150
    heavy = mass >= 20

    # Uses the required ternary operator.
    return "REJECTED" if (bulky and heavy) else ("SPECIAL" if (bulky or heavy) else "STANDARD")

def _run_examples():
    cases = [
        # STANDARD
        dict(w=10, h=10, l=10, m=1, expect="STANDARD"),
        # SPECIAL by bulky (volume)
        dict(w=100, h=100, l=100, m=1, expect="SPECIAL"),  # volume 1,000,000
        # SPECIAL by bulky (dimension)
        dict(w=151, h=10, l=10, m=1, expect="SPECIAL"),
        # SPECIAL by heavy
        dict(w=10, h=10, l=10, m=20, expect="SPECIAL"),
        # REJECTED by both
        dict(w=200, h=200, l=1, m=25, expect="REJECTED"),
        # Edge: exactly 150 cm side
        dict(w=150, h=10, l=10, m=5, expect="SPECIAL"),
        # Edge: just under both thresholds
        dict(w=100, h=100, l=99.9999, m=19.9999, expect="STANDARD"),
    ]
    for i, c in enumerate(cases, 1):
        got = sort(c["w"], c["h"], c["l"], c["m"])
        assert got == c["expect"], f"Case {i} failed: got {got}, expected {c['expect']}"

_run_examples()
print("All tests passed.")
