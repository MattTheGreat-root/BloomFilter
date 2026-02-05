import math
import random
import string
from bloom import BloomFilter

def theoretical_fp_rate(m, k, n):
    # P ≈ (1 - e^(-kn/m))^k
    return (1 - math.exp(-k * n / m)) ** k

def random_string(length=10):
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))

def test_bloom_filter(n, fp_prob, test_size=5000):
    bf = BloomFilter(n, fp_prob)

    inserted = set()
    for _ in range(n):
        s = random_string()
        inserted.add(s)
        bf.insert(s)

    false_positives = 0
    for _ in range(test_size):
        s = random_string()
        if s not in inserted and bf.contains(s):
            false_positives += 1

    practical_fp = false_positives / test_size
    theoretical_fp = theoretical_fp_rate(bf.m, bf.k, n)

    print("n =", n)
    print("m =", bf.m)
    print("k =", bf.k)
    print("Theoretical FP rate =", theoretical_fp)
    print("Practical FP rate   =", practical_fp)
    print("-" * 40)


if __name__ == "__main__":
    test_bloom_filter(n=1000, fp_prob=0.1)
    test_bloom_filter(n=1000, fp_prob=0.05)
    test_bloom_filter(n=1000, fp_prob=0.01)
