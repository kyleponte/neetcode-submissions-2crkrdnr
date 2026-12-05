class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        wordMap = {}

        for s in strs:
            sortedS = ''.join(sorted(s))
            if sortedS in wordMap:
                wordMap[sortedS].append(s)
            else:
                wordMap[sortedS] = [s]
        res = []
        for key in wordMap:
            res.append(wordMap[key])
        
        return res