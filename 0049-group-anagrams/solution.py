class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}

        for word in strs:
            sortedWord = "".join(sorted(word))
            groups.setdefault(sortedWord, []).append(word)
        
        return list(groups.values())