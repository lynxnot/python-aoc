#!/usr/bin/env python

INFILE = "./2025/d1-input.txt"


def parse():

    with open(INFILE, "r", encoding="utf-8") as f:
        lines = f.readlines()

    parsed = []
    for line in lines:
        if line == "":
            continue

        if line[0] == "L":
            sign = -1
        elif line[0] == "R":
            sign = 1
        else:
            continue

        quot, rem = divmod(int(line[1:]), 100)
        op = rem * sign, quot

        parsed.append(op)

    return parsed


def scan(fun, base, iterable):
    for x in iterable:
        base = fun(base, x)
        yield base


def bounded_add_with_overflow_counter(t1, t2):
    (a, p), (b, q) = t1, t2

    r, c = divmod(a + b, 100)

    ovf = p + q
    if a != 0 and c != 0:
        ovf += abs(r)

    return c, ovf


if __name__ == "__main__":
    parsed = parse()

    svals = list(scan(bounded_add_with_overflow_counter, (50, 0), parsed))

    passwd = len(list(filter(lambda x: x[0] == 0, svals)))
    print("aoc-2025|d01|s1: ", passwd)

    overflows = svals[-1][1]
    print("aoc-2025|d01|s2: ", passwd + overflows)
