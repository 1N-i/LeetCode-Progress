class Solution(object):
    def __init__(self):
        self.alphabet = "abcdefghijklmnopqrstuvwxyz"

    def replaceDigits(self, s):        
        ans = ""
        for i in range(len(s)):
            if s[i] in self.alphabet:
                to_add = s[i]
            else:
                to_add = self.shift(s[i-1], int(s[i]))
            ans += to_add
                
        return ans
        
    def shift(self, c, x):
        return self.alphabet[self.alphabet.index(c) + x]