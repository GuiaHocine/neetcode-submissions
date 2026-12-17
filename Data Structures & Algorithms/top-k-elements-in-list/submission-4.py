from typing import List
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        example:
        k = 2
        nums = [1,1,3,3,3,2]
        result = [3,1]

        counting (O(n)) + sorting O(mlogm) / m is the number of unique elements
        counting(O(n)) + heap queue O(mlog(k)) / k is the size of the queue
        couting (O(n)) + Bucket Sort  = O(n)
        """
        freq = {}
        for x in nums: # O(n)
            freq[x] = freq.get(x,0) + 1  # or we can use default dict also
            # if x not in freq:
                # freq[x] = 1
        # {1:2,3:3,2:1}
        """the max frequency of a number can no be > than the len(nums)
        based on this condition we can use bucket sort:
        every index represent a frequency , the value is a list of value with that frequency 
        max frequency is len(nums) and min is 1 
        """
        bucket_list = [[] for _ in range(len(nums)+1)] # O(n) space
        for number,freq in freq.items(): # O(n)
            bucket_list[freq].append(number) 


        res = []
        for i in range(len(bucket_list)-1, 0, -1): # O(n)
            if len(res) == k:
                break
            else: # O(w) / w < n 
                for num in bucket_list[i]:
                    res.append(num)


        return res
                