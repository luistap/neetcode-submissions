class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        
        original_length = len(nums)
        for i in range(0, original_length, 1):
            nums.append(nums[i])
        
        return nums