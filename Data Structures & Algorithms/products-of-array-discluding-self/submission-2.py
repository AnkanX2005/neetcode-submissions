class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l = [0] * len(nums)
        r = [0] * len(nums)

        l_mul, r_mul = 1, 1
        for i in range(len(nums)):
            j = -i-1
            l[i] = l_mul
            r[j] = r_mul
            l_mul *= nums[i]
            r_mul *= nums[j]

        return [l*r for l, r in zip(l, r)]    