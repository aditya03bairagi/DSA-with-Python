class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        for i in range(len(nums)):
            if val in nums:
                nums.remove(val)
        
        nums.sort()

        k = len(nums)

        return k



