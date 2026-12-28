class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s)!=len(t)): return False
        char_freq={}
        for i in range(97,123):
            char_freq[chr(i)]=0
        for i in range(len(s)):
            char_freq[s[i]]+=1
            char_freq[t[i]]-=1
        for i in range(97,123):
            if(char_freq[chr(i)]!=0):
                return False
        return True