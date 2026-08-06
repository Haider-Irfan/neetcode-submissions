class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''s_len=len(s)
        t_len=len(t)
        s_sorted=sorted(s)
        t_sorted=sorted(t)

        if s_len == t_len:
            if s_sorted == t_sorted:
                return True
            else:
                return False
        else:
            return False'''
        my_dict={}
        char=s.split()
       
         
        print(char)