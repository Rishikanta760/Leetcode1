class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        sum=0
        for i in range(n):
            largest=nums[i]
            smallest=nums[i]
            for j in range(i,n):
                
                largest=max(largest,nums[j])
                smallest=min(smallest,nums[j])              
                sum=sum+(largest-smallest)
        return sum