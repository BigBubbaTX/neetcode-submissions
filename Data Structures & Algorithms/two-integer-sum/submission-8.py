class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = {}
        for i in range(len(nums)):
            dic[nums[i]] = i
        for i in range(len(nums)):
            targets = target - nums[i]
            if targets in dic and i !=dic[targets]:
                return [i,dic[targets]]
        return [2,2]