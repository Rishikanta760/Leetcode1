class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        p=""
        for i in range(len(words)):
            
            p=p+words[i]
            if p==s:
                return True
            if len(p)>len(s):
                return False
        return False