class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        dict_s = {}
        dict_t = {}
        if len(s) != len(t):
            return False
        else:
            for i,j in zip(s,t):
                if i not in dict_s:
                    dict_s[i] = 0 
                dict_s[i] += 1

                if j not in dict_t:
                    dict_t[j] = 0
                dict_t[j] += 1
            
            return dict_s == dict_t
             