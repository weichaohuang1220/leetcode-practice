class Solution:
    #环形数组问题
    def findDuplicate(self, nums: list[int]) -> int:
        s = f = 0

        while True:
            s = nums[s]
            f = nums[nums[f]]
            if s == f:
                break;
        #找到了相遇点

        #找到环的入口
        s = 0
        while s!=f:
            s = nums[s]
            f = nums[f]

        return s



