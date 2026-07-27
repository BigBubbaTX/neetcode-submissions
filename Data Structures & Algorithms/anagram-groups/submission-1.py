class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        solve= {}
        for i in strs:
            count = {}
            for n in range(len(i)):

                if i[n] not in count:
                    count[i[n]] = 0
                count[i[n]]+=1
            key = tuple(sorted(count.items()))
            if key not in solve:
                solve[key] = [i]
            else:
                solve[key].append(i)
        return list(solve.values())