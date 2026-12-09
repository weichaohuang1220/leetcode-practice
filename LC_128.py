class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        "Getting a digit and asking if it is start point"
        m = set(nums)
        longest = 0
        for n in m:
            if n - 1 in m:
                continue
            else:
                start = n + 1
                l = 1
                while start in m:
                    start += 1
                    l += 1
                longest = max(longest, l)
        return longest


