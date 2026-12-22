class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # there are several containers that can be formed 
        # the volumne of a container is : abs(j - i) * min (j,i)
        # goal is to find i,j that maximize abs(j-i) * min(j,i)
        # O(n²) solution is trivial
        # Goal is O(n) time and O(1) space

        """
        an idea: initialise 2 pointers at the border (max distance) and  a max variable.
        and we start going backward. (left pointer go right and right one go left)

        """ 

        l, r = 0, len(heights) - 1
        max_volume = 0

        while l < r:
            width = r - l
            current_volume = width * min(heights[l], heights[r])
            max_volume = max(max_volume, current_volume)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
                
        return max_volume