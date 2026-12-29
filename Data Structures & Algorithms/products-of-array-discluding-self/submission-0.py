class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        num_zeros=[]
        prod_without_zeros=1
        for i in range(len(nums)):
            if(nums[i]==0):
                num_zeros.append(i)
                continue
            prod_without_zeros*=nums[i]
        if(len(num_zeros)>1):
            return [0]*len(nums)
        elif(len(num_zeros)==1):
            answer=[0]*len(nums)
            answer[num_zeros[0]]=prod_without_zeros
            return answer
        
        answer=[]
        for i in range(len(nums)):
            answer.append(int(prod_without_zeros/nums[i]))
        return answer
            


        