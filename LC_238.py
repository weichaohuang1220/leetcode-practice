class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [1] * n
        # prefix sum suffix sum
        # [1,2,3,4]
        # part1 num part2
        # prefix 1 1 2 6
        # suffix 24 12 4 1
        r = 6
        l = 1
        for i in range(n):
            ans[i] = l
            l *= nums[i]
        # completed part1 here

        r = 1
        for i in range(n - 1, -1, -1):
            ans[i] *= r
            r *= nums[i]

        return ans

