class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        sets = collections.defaultdict(int)

        for i in range(len(nums)):
            sets[nums[i]] += 1
            if sets[nums[i]] > 1:
                return True
        
        return False