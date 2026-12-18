class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numberSet = set(nums)
        longest = 0

        for n in nums:
            length = 0
            if n - 1 not in numberSet:
                while n + length in numberSet:
                    length += 1
            longest = max(length, longest)
        
        return longest
