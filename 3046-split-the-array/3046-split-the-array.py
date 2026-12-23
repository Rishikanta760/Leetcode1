class Solution(object):
    def isPossibleToSplit(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        
        n=len(nums)
        nums1=[]
        nums2=[]
        for i in range(n):
            if nums[i] not in nums1:
                nums1.append(nums[i])
            elif nums[i] not in nums2:
                nums2.append(nums[i])
            else:
                return False
        return True

