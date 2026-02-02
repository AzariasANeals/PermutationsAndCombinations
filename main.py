import math

def permutations(n, r):
    return math.factorial(n) // math.factorial(n - r)

def combinations(n, r):
    return math.factorial(n) // (math.factorial(r) * math.factorial(n - r))

def main():
    print("Permutation and Combination Calculator")
    print("------------------------------------")

    try:
        n = int(input("Enter n (total items): "))
        r = int(input("Enter r (items to be chosen or arranged): "))

        if n < 0 or r < 0:
            print("n and r must be non-negative integers.")
            return

        if r > n:
            print("r cannot be greater than n.")
            return

        p = permutations(n, r)
        c = combinations(n, r)

        print(f"\nPermutations P({n}, {r}) = {p}")
        print(f"Combinations C({n}, {r}) = {c}")

    except ValueError:
        print("Please enter valid integers for n and r.")

if __name__ == "__main__":
    main()
