class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        aset = {}
        for i in range(len(nums)):
            if target - nums[i] not in aset:
                aset[nums[i]] = i
            else:
                return [aset.get(target - nums[i]),i]
        