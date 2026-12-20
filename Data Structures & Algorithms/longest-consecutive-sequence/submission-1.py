from typing import List,Set

class Solution:

    def longestConsecutive(self, nums: List[int]) -> int:
        set_nums = (set(nums)) # O(n) and remove duplicates
        nums = list(set_nums)
        seq = []
        longest_seq  = 0
        for i in (nums):
            if (i-1) not in set_nums: # checking in set take O(1) time
                seq = []
                seq.append(i)
                j = i + 1
                while (j in set_nums):
                    seq.append(j)
                    j+=1
                longest_seq = max(len(seq),longest_seq)

        return longest_seq


    """
    
    extreme case complexity calculation:
    ex : [3,5,7,9,11,12] --> append_to takes 0(1) , looping over n elements we end up with O(n) complexity
    ex : [3,4,5,6,7,8,9] -->  O(n) also
    """
