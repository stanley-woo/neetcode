class Solution:
    def maxScore(self, nums1: List[int], nums2: List[int], k: int) -> int:
        pairs = sorted(zip(nums2, nums1), reverse=True)

        heap = []
        cur_sum = 0
        ans = 0

        for n2, n1 in pairs:
            heapq.heappush(heap, n1)
            cur_sum += n1

            if len(heap) > k:
                cur_sum -= heapq.heappop(heap)

            
            if len(heap) == k:
                ans = max(ans, cur_sum * n2)

        return ans