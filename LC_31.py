class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        n = len(nums)
    #从后往前是升序，找到一个断点nums[i]
        i = n -2
        while i >=0 and nums[i]>=nums[i+1]:
            i-=1
    #后往前找一个刚好比nums[i]大的
    #如果i有效
        if i>=0:
            j = n - 1
            while j>=0 and nums[j]<=nums[i]:
                j-=1
            #交换i,j
            nums[i],nums[j] = nums[j],nums[i]

        #反转i后面的元素
        nums[i+1::] = nums[i+1::][::-1]



