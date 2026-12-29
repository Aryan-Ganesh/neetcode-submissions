class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res=[1]
        prod=1
        for i in range(0,len(nums)-1):
            prod*=nums[i]
            res.append(prod)
        prod=1
        for j in range(len(nums)-1,0,-1):
            prod*=nums[j]
            res[j-1]*=prod
        return res
            


        