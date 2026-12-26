class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        bulbs.sort()
        s=[]
        j=0
        count=1
        for i in range(1,len(bulbs)):
            if bulbs[j]==bulbs[i]:
                count+=1
            else:
                if count%2==1:
                    s.append(bulbs[j])
                j=i
                count=1
        if len(bulbs)>0 and count%2==1:
            s.append(bulbs[j])
        return s