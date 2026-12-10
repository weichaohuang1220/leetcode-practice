class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        # 1 2 3 4 5 6 7
        # 7 6 5 4 3 2 1
        # 5 6 7 1 2 3 4
        #Reverse three times

        def reserve(i,j,nums):
            while i<=j:
                nums[i],nums[j]=nums[j],nums[i]
                i+=1
                j-=1
        n = len(nums)
        k = k % n # Perhaps k > n
        reserve(0,n-1,nums)
        reserve(0,k-1,nums)
        reserve(k,n-1,nums)