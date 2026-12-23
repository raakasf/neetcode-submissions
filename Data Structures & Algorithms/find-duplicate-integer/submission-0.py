class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        dup = set()

        for num in nums:
            if num not in dup:
                dup.add(num)
            else:
                return num
        return 0