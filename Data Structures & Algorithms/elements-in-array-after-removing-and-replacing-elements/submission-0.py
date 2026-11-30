class Solution:
    def elementInNums(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums)
        ans = []

        for time, index in queries:
            phase = time % (2 * n)
            if phase < n :
                ans.append(nums[phase + index] if phase + index < n else -1)
            else:
                ans.append(nums[index] if index < phase - n else -1)
        
        return ans