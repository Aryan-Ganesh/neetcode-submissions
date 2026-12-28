class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq=[]
        for i in range(10000):
            freq.append([])
        int_freq={}
        for i in nums:
            if(int_freq.get(i,-1)==-1):
                int_freq[i]=1
            int_freq[i]+=1
        for i in int_freq.keys():
            freq[int_freq[i]].append(i)
        index=10000-1
        answer=[]
        while k>0:
            if(freq[index]==[]):
                index-=1
            else:
                answer.append(freq[index].pop())
                k-=1
        return answer