class Solution:
    def isValid(self, s: str) -> bool:
        left={'(':')','{':'}','[':']'}
        stack=[]
        for i in s:
            if(i in left):
                stack.append(i)
            else:
                if(len(stack)<=0):
                    return False
                if(i!=left[stack.pop()]):
                    return False
        if(len(stack)>0):
            return False
        return True