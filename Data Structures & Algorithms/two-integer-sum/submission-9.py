class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for idx, num in enumerate(nums):
            hashmap[num] = idx

        for i in range(len(nums)):
            desired = target - nums[i]
            if desired in hashmap and hashmap[desired] != i:
                return [i, hashmap[desired]]    