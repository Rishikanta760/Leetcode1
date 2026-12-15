class Solution(object):
    def minMoves(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        mina=max(nums)
        count=0
        for num in nums:
            count+=mina-num
        return count