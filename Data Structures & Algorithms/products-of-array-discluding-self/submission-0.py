class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        zeros_count = 0
        product = 1
        for e in nums:
            if e == 0:
                zeros_count += 1
                if zeros_count > 1:
                    # more than one zero, all elements will be 0, return early
                    return [0] * len(nums)
            else: 
                product *= e
        
        for i in range(len(nums)):

            # edge case, zero division
            if nums[i] == 0:
                nums[i] = product
            elif zeros_count != 0:
                nums[i] = 0
            else:
                # no zeros 
                nums[i] = int(product / nums[i])
        return nums
        

            
