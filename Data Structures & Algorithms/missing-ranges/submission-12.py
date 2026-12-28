class Solution:
    def findMissingRanges(self, nums: List[int], lower: int, upper: int) -> List[List[int]]:
        res = []

        if len(nums) == 0:
            res.append([lower, upper])
            return res

        if lower not in nums:
            # if upper is not the first element
            res.append([lower, nums[0] - 1])
        
        for i in range(1, len(nums)):
            diff = nums[i] - nums[i - 1]
            
            if diff != 1:
                interval = [nums[i - 1] + 1, nums[i] - 1]
                res.append(interval)
        
        if upper not in nums:
            res.append([nums[-1] + 1, upper])
        
        return res