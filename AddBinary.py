class Solution(object):
    def addBinary(self, a, b):
        x = int(a, 2)
        y = int(b, 2)
        s = x + y
        return bin(s)[2:]