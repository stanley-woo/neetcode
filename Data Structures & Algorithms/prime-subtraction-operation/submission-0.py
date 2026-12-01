from bisect import bisect_left
import math

class Solution:
    def primeSubOperation(self, nums: List[int]) -> bool:
        max_val = max(nums)
        is_prime = [True] * (max_val + 1)
        is_prime[0] = False
        is_prime[1] = False

        for i in range(2, math.isqrt(max_val) + 1):
            if is_prime[i]:
                for multiple in range(i * i, max_val + 1, i):
                    is_prime[multiple] = False
        
        primes = [i for i in range(2, max_val + 1) if is_prime[i]]

        prev = 0
        for num in nums:
            limit = num - prev

            if limit <= 0:
                return False
            
            idx = bisect_left(primes, limit) - 1
            if idx >= 0:
                num -= primes[idx]
            
            prev = num
        
        return True