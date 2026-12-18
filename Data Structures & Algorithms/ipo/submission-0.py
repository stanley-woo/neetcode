import heapq


class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:
        n = len(capital)
        # 1. Pair and sort projects ascending by required capital (locked pool)
        projects = sorted(zip(capital, profits))
        # Initialize pointer outside the loop so each project is pushed at most once
        curr_idx = 0

        # 2. Max-heap (via negation) holding profits of all unlocked projects
        max_profit_heap = []

        for _ in range(k):
            # 3. Unlock every remaining project affordable with current capital w
            while curr_idx < n and projects[curr_idx][0] <= w:
                heapq.heappush(max_profit_heap, -projects[curr_idx][1])
                curr_idx += 1

            # 4. Stop early if no affordable project remains to pick
            if not max_profit_heap:
                break

            # 5. Greedily execute the highest-profit unlocked project and grow w
            w += -heapq.heappop(max_profit_heap)

        return w