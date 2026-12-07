import heapq
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        m = defaultdict(int)
        for i in nums:
            m[i] += 1

        pq = []
        for key, val in m.items():
            heapq.heappush(pq, (-val, key))

        res = []
        for i in range(k):
            res.append(heapq.heappop(pq)[1])

        return res

        """
        Priority Queue
        heapq.push
        heapq.pop()

        """
