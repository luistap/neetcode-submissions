class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # first pass
        map = {}
        for i in range(len(nums)):
            # build map and store differences
            map[target - nums[i]] = i
        
        # second pass, look for a match
        for i in range(len(nums)):
            # do we have a match?
            if map.get(nums[i]) is not None and map.get(nums[i]) != i:
                # we have a match, just return
                return [i, map.get(nums[i])]
        
        return []
