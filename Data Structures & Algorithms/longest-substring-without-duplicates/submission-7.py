class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        tracking_duplicate = set()
        max_length = 0
        local_length = 0
        for r in range(len(s)):
            while s[r] in tracking_duplicate:
                max_length = max(max_length,local_length)
                tracking_duplicate.remove(s[l])
                l = l + 1
                local_length = local_length - 1
            tracking_duplicate.add(s[r])
            local_length = local_length + 1
        
        return max(max_length,local_length)