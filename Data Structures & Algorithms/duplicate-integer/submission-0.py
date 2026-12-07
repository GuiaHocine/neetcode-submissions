class Solution: # O(N) time complexity and O(N) memory
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = {} # O(n) grows 
        for i in nums: # not using indices it is good !
            if i in seen: # a dict use hashing to locate in 0(1) time . so over the loop in take O(n)
                return True
            else:
                seen[i] = 1         
        return False

