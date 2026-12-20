"""Sum of squares of the even integers on one input line.

The grader mounts one test file in the input directory and expects the
answer in the output directory under the same stem: /input/<id>.in is
answered by /output/<id>.out.  grade-local's process driver hands those
directories over as MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR instead, so
both variables are honoured with the mounted paths as fallbacks.

Integers may run to 1,000 digits, far past 64 bits, so the sum is kept
in Python's exact integers throughout.  Negative evens count (their
square is positive), zero adds nothing, and a line with no even integer
answers 0.
"""

import os


EVEN_LAST_DIGITS = frozenset(b"02468")


def even_square_sum(tokens):
    """Return the sum of squares of the even integers among tokens.

    Parity is read from each token's last digit byte, so an odd integer
    is never converted at all -- worthwhile when odd values run to
    1,000 digits.  Squares of repeated even values are cached, since a
    line may repeat a small set of values thousands of times.
    """
    total = 0
    squares = {}
    for token in tokens:
        if token[-1] not in EVEN_LAST_DIGITS:
            continue
        square = squares.get(token)
        if square is None:
            value = int(token)
            square = value * value
            squares[token] = square
        total += square
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    for name in names:
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = even_square_sum(data.split())
        os.makedirs(output_dir, exist_ok=True)
        out_name = name[: -len(".in")] + ".out"
        with open(os.path.join(output_dir, out_name), "w") as handle:
            handle.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
