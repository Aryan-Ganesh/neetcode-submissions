class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strs_freq={}
        for i in range(len(strs)):
            freq=[]
            for j in range(26):
                freq.append(0)
            for j in range(len(strs[i])):
                freq[ord(strs[i][j])-97]+=1
            tup_freq=tuple(freq)
            if(strs_freq.get(tup_freq,[])==[]):
                strs_freq[tup_freq]=[strs[i]]
            else:
                strs_freq[tup_freq].append(strs[i])
        answer=[]
        for i in strs_freq.keys():
            answer.append(strs_freq[i])
        return answer