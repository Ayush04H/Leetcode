class Solution:
    def majorityElement(self, items: list[int]) -> int:
        counts = dict(Counter(items))
        threshold = len(items) // 2
        for item, count in counts.items():
            if count > threshold:
                return item
        