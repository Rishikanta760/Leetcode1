class Solution(object):
    def getConcatenation(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        ans=[]
        for i in range(len(nums)):
            #while ans[i]==nums[i] and ans[i+len(nums)]==nums[i]:
            ans.append(nums[i])
        n=ans+nums
        return n