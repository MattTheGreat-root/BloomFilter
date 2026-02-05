import math
import mmh3

def fnv1a_hash(data, seed=0):
    fnv_prime = 0x01000193
    hash_ = 0x811c9dc5 ^ seed

    for b in data.encode("utf-8"):
        hash_ ^= b
        hash_ = (hash_ * fnv_prime) & 0xffffffff

    return hash_

class BloomFilter:
    '''
    MurmurHash3 + FNV-1a HASHING
    n = Number of items expected to be stored in bloom filter
    fp_prob = False Positive probability
    '''

    def __init__(self, n, fp_prob):
        self.n = n
        self.fp_prob = fp_prob

        self.m = self._get_size(n, fp_prob)
        self.k = self._get_hash_count(self.m, n)

        self.bit_array = [0] * self.m

    def insert(self, item):
        for i in range(self.k):
            h1 = mmh3.hash(item, i) % self.m
            h2 = fnv1a_hash(item, i) % self.m
            self.bit_array[h1] = 1
            self.bit_array[h2] = 1

    def contains(self, item):
        for i in range(self.k):
            h1 = mmh3.hash(item, i) % self.m
            h2 = fnv1a_hash(item, i) % self.m
            if self.bit_array[h1] == 0 or self.bit_array[h2] == 0:
                return False
        return True

    @staticmethod
    def _get_size(n, p):
        return int(-(n * math.log(p)) / (math.log(2) ** 2))

    @staticmethod
    def _get_hash_count(m, n):
        return max(1, int((m / n) * math.log(2)))

