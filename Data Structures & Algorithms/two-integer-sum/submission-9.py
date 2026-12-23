class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash = {}

        for i, num in enumerate(nums):
            hash[num] = i

        for i, num in enumerate(nums):
            complement = target - num
            if complement in hash and i != hash[complement]:
                return [i, hash[complement]]
            else:
                hash[complement] = i
        
        return [-1, -1]