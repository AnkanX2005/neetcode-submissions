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

        '''
        [1, 2, 3, 4]

        l = [0, 0, 0, 0]
        r = [0, 0, 0, 0]
        l_mul, r_mul = 1, 1

        i = 0, j = -1
        l = [ 1, 0, 0, 0]
        r = [0, 0, 0, 1]
        l_mul = 1 * 1 = 1
        r_mul = 1 * 6 = 6
        i = 1, j = -2
        l = [1, 1, 0, 0]
        r = [0, 0, 6, 1]
        l_mul = 1 * 2 = 2
        r_mul = 6 * 4 = 24
        i = 2, j = -3
        l = [1, 1, 2, 0]
        r = [0, 24, 6, 1]
        l_mul = 2*4 = 8
        r_mul = 24*2 = 48
        i = 3, j = -4
        l = [1, 1, 2, 8]
        r = [48, 24, 6, 1]

        loop ends

        final answer = [1*48, 1*24, 2*6, 8*1] = [48, 24, 12, 8]
        '''