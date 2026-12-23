class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash = Counter(nums)

        ls = hash.most_common(k)
        ans = []

        for k, v in ls:
            ans.append(k)

        return ans


        