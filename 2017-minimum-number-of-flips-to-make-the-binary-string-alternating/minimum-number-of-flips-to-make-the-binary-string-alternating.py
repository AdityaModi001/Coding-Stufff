import sys
class Solution:
    def minFlips(self, s: str) -> int:
        n = len(s)
        s = s + s 
        s1, s2 = '',''

        for i in range(2*n):
            if i % 2 ==0:
                s1 += '1'
                s2 += '0' 
            else:
                s1 += '0' 
                s2 += '1' 
        
        # i,j = 0 ,0 
        f1,f2 = 0 , 0 
        for i in range(n):
            if s[i] != s1[i]:
                f1 += 1
            if s[i] != s2[i]:
                f2 += 1
        s1 = s1 + s1
        s2 = s2 + s2
        res = min(f1,f2)
        i,j = 1, n
        while j < 2*n:
            if s[i-1] != s1[i-1]:
                f1 -= 1
            if s[j] != s1[j]:
                f1 += 1
            if s[i-1] != s2[i-1]:
                f2 -= 1    
            if s[j] != s2[j]:
                f2 += 1
            res = min(res,f1,f2)

            i += 1
            j += 1
        return res
        