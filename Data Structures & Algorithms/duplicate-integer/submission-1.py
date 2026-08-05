class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        j = None
        for i in range(len(nums)):
            if nums[i] == j:
                return True
            j = nums[i]
        return False
