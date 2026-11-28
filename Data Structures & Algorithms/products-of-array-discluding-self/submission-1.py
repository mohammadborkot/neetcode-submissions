class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # compute prefix products
        prefix = [1] * len(nums)
        product = 1
        for i in range(0, len(nums)):
            if i == 0:
                continue
            else:
                prefix[i] = nums[i - 1] * product
                product = prefix[i]

        # compute suffix products
        suffix = [1] * len(nums)
        product = 1
        for i in range(len(nums) - 1, -1, -1):
            if i == len(nums)-1:
                continue
            else:
                suffix[i] = nums[i + 1] * product
                product = suffix[i]

        # compute result
        for i in range(0, len(suffix)):
            prefix[i] *= suffix[i]
        
        return prefix