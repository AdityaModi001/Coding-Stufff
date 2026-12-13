class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        res = ''
        for i in range(1,n,2):
            res += s[i-1]
            res += chr(ord(s[i-1]) + int(s[i]))
        if len(res) < n:
            res += s[-1]
        return res