class Solution:
    def repairCars(self, ranks: List[int], cars: int) -> int:
        low, high = 1, min(ranks) * cars * cars

        freq = Counter(ranks)

        def canRepair(time):
            cur_cars = 0

            for r, count in freq.items():
                cur_cars += count * math.isqrt(time // r)
                if cur_cars >= cars:
                    return True
            
            return False

        ans = 0
        while low <= high:
            mid = low + (high - low) // 2
            if canRepair(mid):
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
        
        return ans