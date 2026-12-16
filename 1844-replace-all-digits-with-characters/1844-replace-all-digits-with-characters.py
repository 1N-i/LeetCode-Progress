class Solution(object):
    def __init__(self):
        self.alphabet = "abcdefghijklmnopqrstuvwxyz"

    def replaceDigits(self, s):        
        ans = ""
        for i in range(len(s)):
            if s[i] in self.alphabet:
                ans += s[i]
            else:
                to_add = self.alphabet[self.alphabet.index(s[i-1]) + int(s[i])]
                ans += to_add
                
        return ans