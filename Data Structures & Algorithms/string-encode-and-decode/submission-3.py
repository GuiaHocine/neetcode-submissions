
# chr & ord
class Solution:

    Delim = "\uE000"
    def encode(self, strs: List[str]) -> str:
        if strs == []:
            return "[]"
        else:
            return self.Delim.join(strs)
    def decode(self, s: str) -> List[str]:
        if s == "[]":
            return []
        return s.split(self.Delim)