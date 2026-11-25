from math import isqrt


def analyze(data):
    d, count = data["d"], data["count"]
    if type(d) is not int or not 2 <= d <= 10_000:
        raise ValueError("d must be an integer from 2 through 10000")
    if type(count) is not int or not 1 <= count <= 20:
        raise ValueError("count must be an integer from 1 through 20")
    root = isqrt(d)
    if root * root == d:
        raise ValueError("d must not be a perfect square")

    offset, divisor, coefficient = 0, 1, root
    prev_x, x = 0, 1
    prev_y, y = 1, 0
    while True:
        prev_x, x = x, coefficient * x + prev_x
        prev_y, y = y, coefficient * y + prev_y
        if x * x - d * y * y == 1:
            break
        offset = divisor * coefficient - offset
        divisor = (d - offset * offset) // divisor
        coefficient = (root + offset) // divisor

    first_x, first_y = x, y
    fundamental = {"x": str(x), "y": str(y)}
    solutions = []
    for _ in range(count):
        solutions.append({"x": str(x), "y": str(y)})
        x, y = first_x * x + d * first_y * y, first_y * x + first_x * y
    return {"d": d, "fundamental": fundamental, "solutions": solutions}

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
