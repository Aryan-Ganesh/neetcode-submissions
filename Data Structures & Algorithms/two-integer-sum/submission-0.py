class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        comp={}
        for i in range(len(nums)):
            if(comp.get(nums[i],-1)>=0):
                return [comp[nums[i]],i]
            comp[target-nums[i]]=i