"""Exact, synthetic demonstration of a finite-evidence inference failure."""


def hypothesis_a(n: int) -> int:
    return n * n


def hypothesis_b(n: int) -> int:
    return n * n + n * (n - 1) * (n - 2) * (n - 3)


def main() -> None:
    observed = range(4)
    assert all(hypothesis_a(n) == hypothesis_b(n) for n in observed)
    n = 4
    assert hypothesis_a(n) != hypothesis_b(n)
    print("Observed agreement: n = 0, 1, 2, 3")
    print(f"Holdout n={n}: A={hypothesis_a(n)}, B={hypothesis_b(n)}")
    print("Gate verdict: universal equality is falsified for this pair.")


if __name__ == "__main__":
    main()
