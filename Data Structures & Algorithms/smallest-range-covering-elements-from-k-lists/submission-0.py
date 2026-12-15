import heapq
class Solution:
    def smallestRange(self, nums: list[list[int]]) -> list[int]:
        pq = []
        curr_max = float("-inf")

        for i in range(len(nums)):
            first_val = nums[i][0]
            heapq.heappush(pq, (first_val, i, 0))
            curr_max = max(curr_max, first_val)
        
        best_l = pq[0][0]
        best_r = curr_max

        while True:
            curr_min, list_idx, elem_idx = heapq.heappop(pq)

            if (curr_max - curr_min) < (best_r - best_l):
                best_l = curr_min
                best_r = curr_max

            if elem_idx + 1 == len(nums[list_idx]):
                break
            
            next_val = nums[list_idx][elem_idx + 1]
            heapq.heappush(pq, (next_val, list_idx, elem_idx + 1))

            curr_max = max(curr_max, next_val)
        return [best_l, best_r]