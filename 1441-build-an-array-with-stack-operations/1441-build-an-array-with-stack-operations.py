class Solution(object):
    def buildArray(self, target, n):
        """
        :type target: List[int]
        :type n: int
        :rtype: List[str]
        """
        s=[]
        ans=[]
        for i in range(1,n+1):
            ans.append(i)
            s.append("Push")
            
            if ans[len(ans)-1]!=target[len(ans)-1]:
                ans.pop()
                s.append("Pop")
            if ans==target:
                break
        return s
