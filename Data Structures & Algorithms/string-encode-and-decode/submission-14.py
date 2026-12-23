class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for word in strs:
            s += str(len(word)) + "/" + word
        return s

    def decode(self, s: str) -> List[str]:
        strs = []
        i = 0
        while i < len(s):
            slash = s.find("/", i)
            length = int(s[i:slash])
            word = s[slash + 1 : slash + 1 + length]
            strs.append(word)
            i = slash + 1 + length
        return strs