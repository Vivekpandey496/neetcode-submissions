class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        a = set()
        for i in range(len(nums)):
            if target - nums[i] in a:
                return [nums.index(target-nums[i]),i]
            else:
                a.add(nums[i])
        return False