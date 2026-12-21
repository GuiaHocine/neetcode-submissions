class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # [-3,3,4,-3,1,2]
        # sums to zero  + no duplicates
        # [-3,-3,1,2,3,4] ---> O(nlogn)
        # looping over  the first element: 
            # if its the same as previous one we pass 
            # if its > 0 we pass also
            # two pointer to check the delta (difference)
            # if a set of solutions exists for first element == -3
            # then to remove duplicates we need to skip -3 if it appears next
        result = []
        nums.sort()
        for i,x in enumerate(nums):
            if x > 0:
                break
            else:
                if i > 0 and x == nums[i-1]:
                    continue
                else:
                    l,r = i+1,len(nums) - 1
                    while l < r:
                        if x + nums[l] + nums[r] > 0:
                            r -= 1
                        elif x + nums[l] + nums[r] < 0:
                            l += 1
                        else:
                            result.append([x,nums[l],nums[r]])
                            l = l + 1
    
                            while nums[l] == nums[l-1] and l < r:
                                l = l +1
        return result
