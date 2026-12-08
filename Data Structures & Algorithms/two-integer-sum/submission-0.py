class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        my_dict = {}
        for i in range(len(nums)):
            if nums[i] in my_dict:
                index_0 = my_dict[nums[i]]
                index_1 = i    
                return [index_0,index_1]
            else:    
                diff = (target-nums[i])
                my_dict[diff] = i
