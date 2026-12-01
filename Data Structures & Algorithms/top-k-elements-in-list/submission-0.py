class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict = {}

        for num in nums:
            if num not in dict:
                dict[num] = 0
            dict[num] += 1

        sorted_items = sorted(dict.items(), key = lambda x: x[1], reverse = True)

        return [num for num, _ in sorted_items[:k]]
