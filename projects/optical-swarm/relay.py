"""SW-1a. Illustrative independent erasures on a single route."""
from math import ceil, exp, expm1, log1p


def failure(hops, counts, bits=1):
    if min(hops, counts, bits) <= 0:
        raise ValueError("Expected positive hops, counts and bits")
    return -expm1(hops * bits * log1p(-exp(-counts)))


if __name__ == "__main__":
    for spacing_um in (5, 20, 100):
        hops = ceil(1_000_000 / spacing_um)
        for counts in (16, 32):
            print(f"{hops} hops, {counts} counts, one bit {failure(hops, counts):.6g}, "
                  f"1000 bits {failure(hops, counts, 1000):.6g}")
