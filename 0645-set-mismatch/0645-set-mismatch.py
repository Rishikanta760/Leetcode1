class Solution(object):
    def findErrorNums(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n=len(nums)
        sum1=n*(n+1)//2
        sum2=sum(set(nums))
        sum3=sum(nums)  
        d=sum1-sum2
        e=sum3-sum2
        return[e,d]