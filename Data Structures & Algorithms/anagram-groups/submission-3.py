class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagram = defaultdict(list)

        for s in strs:
            char = [0] * 26

            for letter in s:
                char[ord(letter) - ord('a')] += 1

            anagram[tuple(char)].append(s)

        return list(anagram.values())