class Solution:

    delim = "qwertyuiopasdfghjklzxcvbnm1234567890"

    def encode(self, strs: list[str]) -> str:
        
        encoded = self.delim if strs else ""

        encoded += self.delim.join(strs)
        print(encoded)
        return encoded

    def decode(self, s: str) -> list[str]:

        decoded = s.split(self.delim)
        decoded.pop(0)
        return decoded