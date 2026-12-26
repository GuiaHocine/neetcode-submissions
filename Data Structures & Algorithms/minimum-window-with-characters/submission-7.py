class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if s == t:
            return s

        freq_t = {}
        for c in t:
            freq_t[c] = freq_t.get(c, 0) + 1

        freq_s = {}
        for c in s:
            freq_s[c] = freq_s.get(c, 0) + 1

        for c in freq_t:
            if freq_s.get(c, 0) < freq_t[c]:
                return ""

        dynamic_dict_1 = {}
        dynamic_dict = {}

        min_length = len(s)
        l_substring, r_substring = 0, len(s) - 1

        l = 0

        for r in range(len(s)):

            current_character = s[r]

            if current_character in freq_t:

                dynamic_dict_1[current_character] = min(
                    dynamic_dict_1.get(current_character, 0) + 1,
                    freq_t[current_character]
                )

                dynamic_dict[current_character] = (
                    dynamic_dict.get(current_character, 0) + 1
                )

                if dynamic_dict_1 == freq_t:

                    # Remove redundant characters
                    while l < r:

                        if s[l] not in freq_t:
                            l += 1

                        elif dynamic_dict[s[l]] > freq_t[s[l]]:
                            dynamic_dict[s[l]] -= 1
                            l += 1

                        else:
                            break

                    # Record the minimized valid window
                    if r - l + 1 < min_length:
                        min_length = r - l + 1
                        l_substring, r_substring = l, r

        return s[l_substring:r_substring + 1]