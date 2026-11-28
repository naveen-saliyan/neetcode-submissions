class Solution:
    def search(self, nums: List[int], target: int) -> int:
       
        if len(nums)==1 and nums[0]==target:
            return 0
        for i in range(len(nums)):
            if nums[i]==target:
                return i
        return -1
        