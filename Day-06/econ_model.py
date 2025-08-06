"""Day 06 - Short-run Production, Diminishing Returns and Cobb-Douglas."""
import numpy as np
from scipy.optimize import minimize_scalar


def total_product(labour):
    """Short-run TP with capital fixed: Q = 6L^2 - 0.2L^3."""
    return 6 * labour ** 2 - 0.2 * labour ** 3


def marginal_product(labour):
    return 12 * labour - 0.6 * labour ** 2


def average_product(labour):
    return total_product(labour) / labour


def cobb_douglas(k, l, a_const=2.0, alpha=0.4, beta=0.6):
    return a_const * k ** alpha * l ** beta


def main():
    print(" L      TP      MP      AP")
    for l in range(1, 21, 3):
        print(f"{l:2d} {total_product(l):8.1f} {marginal_product(l):7.1f} "
              f"{average_product(l):7.1f}")
    res = minimize_scalar(lambda l: -marginal_product(l), bounds=(1, 25),
                          method="bounded")
    print(f"\nDiminishing returns set in at L = {res.x:.2f} (max MP)")
    res_ap = minimize_scalar(lambda l: -average_product(l), bounds=(1, 25),
                             method="bounded")
    l_ap = res_ap.x
    print(f"AP peaks at L = {l_ap:.2f}; MP there = {marginal_product(l_ap):.2f}"
          f" ~ AP = {average_product(l_ap):.2f}")
    # Cobb-Douglas returns to scale
    base = cobb_douglas(100, 50)
    doubled = cobb_douglas(200, 100)
    print(f"\nCobb-Douglas output {base:.1f} -> {doubled:.1f} when inputs double")
    print(f"Output ratio = {doubled / base:.3f} (alpha + beta = 1.0 -> CRS)")
    # Marginal products and MRTS
    k, l = 100, 50
    mp_l = 0.6 * cobb_douglas(k, l) / l
    mp_k = 0.4 * cobb_douglas(k, l) / k
    print(f"MPL = {mp_l:.3f}, MPK = {mp_k:.3f}, MRTS = {mp_l / mp_k:.3f}")
    print("Labour grid:", np.round(np.linspace(0, 20, 5), 1))


if __name__ == "__main__":
    main()
