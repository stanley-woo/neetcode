class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        max_val = 0
        cur_streak = 0
        ans = 0

        for num in nums:
            if num > max_val:
                max_val = num
                cur_streak = 1
                ans = 1
            elif num == max_val:
                cur_streak += 1
                ans = max(ans, cur_streak)
            else:
                cur_streak = 0
        
        return ans