class Solution(object):
    def checkString(self, s):
        """
        :type s: str
        :rtype: bool
        """
        a=False
        b=True
        for i in s:
            if i=='b':
                a=True
            elif i=='a' and a:
                b=False
                break
        return b