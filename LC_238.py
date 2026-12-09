# 对于left 第一个索引还是1 其余的索引还是前缀积A；对于right 最后一个索引是1，其余索引是后缀积B。


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:

        n = len(nums)
        res = [1] * n

        left = 1  # A[i+1] =A[i] * nums[i]
        for i in range(n):
            res[i] = left
            left *= nums[i]

        right = 1
        for i in range(n - 1, -1, -1):
            res[i] *= right
            right *= nums[i]
        return res




