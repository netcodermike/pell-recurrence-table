from math import isqrt


def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("Provide an object with d and count")
    d, count = data.get("d"), data.get("count")
    if type(d) is not int or not 2 <= d <= 10_000:
        raise ValueError("d must be an integer from 2 through 10000")
    if type(count) is not int or not 1 <= count <= 20:
        raise ValueError("count must be an integer from 1 through 20")
    norm = data.get("norm", 1)
    if type(norm) is not int or norm not in (-1, 1):
        raise ValueError("norm must be -1 or 1")
    root = isqrt(d)
    if root * root == d:
        raise ValueError("d must not be a perfect square")

    offset, divisor, coefficient = 0, 1, root
    prev_x, x = 0, 1
    prev_y, y = 1, 0
    negative_fundamental = None
    while True:
        prev_x, x = x, coefficient * x + prev_x
        prev_y, y = y, coefficient * y + prev_y
        residual = x * x - d * y * y
        if residual == 1:
            break
        if residual == -1 and negative_fundamental is None:
            negative_fundamental = x, y
        offset = divisor * coefficient - offset
        divisor = (d - offset * offset) // divisor
        coefficient = (root + offset) // divisor

    first_x, first_y = x, y
    if norm == -1:
        if negative_fundamental is None:
            return {"d": d, "norm": norm, "fundamental": None, "solutions": []}
        x, y = negative_fundamental
    fundamental = {"x": str(x), "y": str(y)}
    solutions = []
    for _ in range(count):
        solutions.append({"x": str(x), "y": str(y)})
        x, y = first_x * x + d * first_y * y, first_y * x + first_x * y
    result = {"d": d, "fundamental": fundamental, "solutions": solutions}
    if "norm" in data:
        result["norm"] = norm
    return result

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8-sig")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
