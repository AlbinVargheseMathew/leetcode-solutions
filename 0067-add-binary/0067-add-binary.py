class Solution:
    def addBinary(self, a: str, b: str) -> str:
        a = int(a,2)
        b = int(b,2)
        result = a + b
        convert = bin(result)
        return convert[2:]
        