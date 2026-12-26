class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        r = l = len(nums) - 1
        cnt = 0

        for _ in range(len(nums)-1, -1, -1):
            if nums[l] == val:
                cnt += 1
                if l == r:
                    l -= 1
                    r -= 1
                else:
                    nums[l], nums[r] = nums[r], nums[l]
                    r -= 1
                    l -= 1
            else:
                l -= 1


        return len(nums) - cnt
