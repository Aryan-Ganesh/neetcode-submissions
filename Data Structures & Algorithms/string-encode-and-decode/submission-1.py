class Solution:

    def encode(self, strs: List[str]) -> str:
        s=""
        for i in range(len(strs)):
            s+=chr(len(strs[i]))
            s+=strs[i]
        print(s)
        return s
    def decode(self, s: str) -> List[str]:
        strs=[]
        index=0
        while(index<len(s)):
            jump=ord(s[index])
            index+=1
            word=""
            for i in range(index,index+jump):
                word+=s[i]
            index+=jump
            strs.append(word)
        return strs