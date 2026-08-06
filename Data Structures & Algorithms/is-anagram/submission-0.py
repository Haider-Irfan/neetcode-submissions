class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_len=len(s)
        t_len=len(t)
        s_sorted=sort(s)
        t_sorted=sort(t)

        if s_len == t_len:
            if s_sorted == t_sorted:
                return True

