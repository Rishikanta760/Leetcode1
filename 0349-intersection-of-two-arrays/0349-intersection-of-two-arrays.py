class Solution(object):
    def intersection(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        n=len(nums1)
        m=len(nums2)
        arr=[]
        for i in range(n):
            for j in range(m):
                if nums1[i]==nums2[j] and nums1[i] not in arr:
                   arr.append(nums1[i])
        return arr
