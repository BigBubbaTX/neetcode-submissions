class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic_1 = {}
        for i in range(len(s)):
            if s[i] not in dic_1:
                dic_1[s[i]] = 0
            dic_1[s[i]] +=1
        dic_2 = {}
        for i in range(len(t)):
            if t[i] not in dic_2:
                dic_2[t[i]] = 0
            dic_2[t[i]] +=1
        return dic_1 == dic_2
        
            
