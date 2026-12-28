class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # [6,1,2,3,4,5]
        # [5,6,1,2,3,4]
        # [4,5,6,1,2,3]
        #  is binary search
        #  whatever the number of rotation we make , we have 2 subsequence sorted array
        # every element in the left sorted array is greater than any element if the right subsequence  array.
        
        l,r = 0,len(nums) - 1
        if len(nums) == 1:
            if nums[0] == target: return 0
        if len(nums) == 0:
            return -1
    
        while l <= r:
            mid  = (l+r+1) // 2
            
            if nums[mid] == target:
                return mid
            
            if nums[l] <= nums[r]:
                if nums[mid] > target:
                    r = mid - 1
                elif nums[mid] < target:
                    l = mid + 1 
                else:
                    return mid
                continue

            if target >= nums[l]:
                l = l 
                if nums[mid] > target:
                    r = mid - 1
                    continue
                if nums[l] <= nums[mid] <= target:
                    l = mid + 1 
                else:
                    r = mid - 1
            else:
                r = r 
                if nums[mid] < target:
                    l = mid + 1
                    continue
                if nums[mid] > nums[r]:
                    l = mid + 1
                if target < nums[mid] <= nums[r]:
                    r = mid - 1

        return -1