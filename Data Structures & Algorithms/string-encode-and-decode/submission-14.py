class Solution:

    # By default, split turns an empty string into a list with an empty string e.g. [""]
    # Using delimiter matches everything BEFORE the delim, including empty string.
    # Adding our delim to the front of a list with content means it always adds an extra empty string at the start of the list.
    # Now, I always pop the first element off the decoded list.
    #   If the initial string was empty: no delim added and split gives [""] which gets popped to []
    #   If initial string was NOT empty: delim added and split gives ["", "WORD", "..."] which gest popped to ["WORD", "..."]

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