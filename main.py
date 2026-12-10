"""Tiny LIS solver: length of the longest increasing subsequence."""
import bisect
import os


def lis_length(values):
    tails = []
    for value in values:
        index = bisect.bisect_left(tails, value)
        if index == len(tails):
            tails.append(value)
        else:
            tails[index] = value
    return len(tails)


def main():
    names = sorted(os.listdir("/input"))
    name = names[0]
    with open(os.path.join("/input", name)) as handle:
        values = [int(token) for token in handle.read().split()]
    answer = lis_length(values)
    os.makedirs("/output", exist_ok=True)
    stem = name.rsplit(".", 1)[0]
    with open(os.path.join("/output", stem + ".out"), "w") as handle:
        handle.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
