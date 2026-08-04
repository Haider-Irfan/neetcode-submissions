class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """s_len=len(s)
        t_len=len(t)
        s_sorted=sorted(s)
        t_sorted=sorted(t)

        if s_len == t_len:
            if s_sorted == t_sorted:
                return True
            else:
                return False
        else:
            return False"""

        s_len = len(s)
        t_len = len(t)
        my_dict = {}

        if s_len == t_len:
            
            for char in s:
                if char in my_dict:
                    my_dict[char] += 1
                else:
                    my_dict[char] = 1

            for char in t:
                if char in my_dict:
                    my_dict[char] -= 1
                else:
                    my_dict[char] = 1

            for value in my_dict.values():
                if value != 0:
                    return False

            return True
        else:
            return False
