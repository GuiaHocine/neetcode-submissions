class Solution:
    def findMin(self, nums: List[int]) -> int:
        # any rotation that we make (n - 1) will produce two sorted subsequence array:
        # the elements of the left sequence are always greater then the element of the right sequence
        # we take the mid value and  check in which subsequence it exists (left or right)
        # if it exists in the left we would like to eliminate the left  of m (upd l)
        # if it exits on the right we would like to eliminate the right of m (upd r)
        # until l and r represent a sorted subsquence array, because l < r the min in that subsquence  is in the left
        l,r = 0,len(nums) - 1 
        res = float('infinity')
        while l <= r :
            if nums[l] < nums[r]:  # we are in a sorted sequence
                res = min(res,nums[l])
                break 
            mid = (l + r) // 2
            res = min(res,nums[mid])
            if nums[mid] >= nums[l]:
                l = mid + 1
            else:
                r = mid - 1
        return res

