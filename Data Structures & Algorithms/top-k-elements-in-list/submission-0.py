class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        for i in nums:
            if i not in dic:
                dic[i]=0
            dic[i]+=1
        print(dic)
        solve = [[] for _ in range(len(nums) + 1)]
        true_solve =[]
        l=0
        for i in dic:
            solve[dic[i]].append(i)
        for i in range(len(solve)):
            if solve[-i] is not None:
                for j in range(len(solve[-i])):
                    if l < k:
                        true_solve.append(solve[-i][j])
                        l+=1
                    else:
                        return true_solve
        return true_solve  