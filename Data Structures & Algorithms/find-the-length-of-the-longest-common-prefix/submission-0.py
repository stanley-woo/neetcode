class Solution:
    def longestCommonPrefix(self, arr1: List[int], arr2: List[int]) -> int:
        prefixes = set()
        
        for num in arr1:
            prefix = ''
            for char in str(num):
                prefix += char
                if prefix not in prefixes:
                    prefixes.add(prefix)
        
        ans = 0
        for num in arr2:
            prefix = ''
            for char in str(num):
                prefix += char
                if prefix in prefixes:
                    ans = max(ans, len(prefix))
        
        return ans
