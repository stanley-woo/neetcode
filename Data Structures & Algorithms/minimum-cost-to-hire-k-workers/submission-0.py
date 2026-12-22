class Solution:
    def mincostToHireWorkers(self, quality: list[int], wage: list[int], k: int) -> float:
        # 1. Sort workers ascending by minimum rate (wage / quality)
        workers = sorted((w / q, q) for w, q in zip(wage, quality))

        max_q_heap = []  # Max-heap via negated quality (-q) to evict the largest quality
        total_q = 0
        ans = float("inf")

        for ratio, q in workers:
            # 2. Add current worker; its ratio is the group's binding rate R
            heapq.heappush(max_q_heap, -q)
            total_q += q

            # 3. Evict the largest quality whenever we exceed k workers
            if len(max_q_heap) > k:
                total_q += heapq.heappop(max_q_heap)  # popped value is negative

            # 4. Compute cost for the k smallest qualities compatible with this rate
            if len(max_q_heap) == k:
                ans = min(ans, ratio * total_q)

        return ans