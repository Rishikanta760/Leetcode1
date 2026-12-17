class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        a=0
        s=[]
        n=len(nums)
        for i in range(n):
            a=a+nums[i]
            s.append(a)
        total=s[-1]
        min_diff=float('inf')
        ansidx=0
        for i in range(n):
            left=s[i]//(i+1)
            if i==n-1:
                right=0
            else:
                right=(total-s[i])//(n-i-1)
            diff=abs(left-right)
            if diff<min_diff:
                min_diff=diff
                ansidx=i
        return ansidx