class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        freq={}
        for num in nums:
            freq[num]=freq.get(num,0)+1
        longest=0
        for num in freq:
            if num-1 not in freq:
                count=1
                
                while num+1 in freq:
                    num=num+1
                    count=count+1
                longest=max(longest,count)
        return longest
                

        