
from typing import List
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        for s in strs:
            counts = [0]*26 # 26 characters in the alphabets
            for c in s:
                counts[ord(c) - ord("a")] += 1
            if tuple(counts) not in res:
                res[tuple(counts)] = []
            res[tuple(counts)].append(s) # key = tuple and value = list of strings
        return list(res.values())
    