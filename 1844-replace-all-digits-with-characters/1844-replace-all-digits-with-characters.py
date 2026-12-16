class Solution(object):
    def __init__(self):
        self.alphabet = "abcdefghijklmnopqrstuvwxyz"

    def replaceDigits(self, s):
        ans = ""
        for i in range(len(s)):
            if s[i] in self.alphabet:
                ans += s[i]
            else:
                ans += self.shift(s[i-1], int(s[i]))
                
        return ans
        
    def shift(self, c, x):
        return self.alphabet[self.alphabet.index(c) + x]