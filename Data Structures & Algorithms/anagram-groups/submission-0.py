class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []
        dic_nam = {}
        for i in strs:
            sort = ''.join(sorted(i))
            if sort in dic_nam:
                dic_nam[sort].append(i)
            else:
                dic_nam[sort] = [i]
        for i in dic_nam.values():
            res.append(i)
        return res