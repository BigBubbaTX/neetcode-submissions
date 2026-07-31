class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False
        dic_1 = {}
        for i in s:
            if i not in dic_1:
                dic_1[i] = 0
            dic_1[i] +=1
        dic_2 = {}
        for i in t:
            if i not in dic_2:
                dic_2[i] = 0
            dic_2[i] +=1
        return dic_1 == dic_2
        
            
