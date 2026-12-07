class Solution:
    def findUnsortedSubarray(self, a: list[int]) -> int:

        b = sorted(a)
        n = len(a)
        head, tail = 0, n - 1

        while head < n and b[head] == a[head]:
            head += 1
        while tail >= 0 and b[tail] == a[tail]:
            tail -= 1

        if head > tail:
            return 0

        return tail - head + 1    