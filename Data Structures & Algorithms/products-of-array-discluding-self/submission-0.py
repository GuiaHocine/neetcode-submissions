class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        res = []
        brute force solution:

        for  i in nums:
            product_i = 1
            for j in nums:
                if i == j:
                    pass
                else:
                    product_i = product_i * j
            res.append(product_i)
        """
        n = len(nums)
        prefix_output = [1]*n # calculating the product of left size of every elements
        suffix_output = [1]*n # calculating the product of right size of every elements
        
        prefix = 1 
        for i in range(n): # 0(n)
            prefix_output[i] = prefix
            prefix = prefix * nums[i]
        
        suffix = 1 
        for i in range(n-1,-1,-1): # O(n)
            suffix_output[i] = suffix
            suffix = nums[i] * suffix

        return [suffix_output[i] * prefix_output[i] for i in range(n)] # O(n)