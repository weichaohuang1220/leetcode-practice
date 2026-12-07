class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        # monotonic stack
        # Following an increment stack until meeting with x < top in stack
        # Meet with decision point x
        # Popping up all elements in stack until one is smaller than x
        # Recording all read, and updating the best
        # width: i l
        # height: j
        stack = []
        best = 0

        for i, h in enumerate(heights):
            while stack and h < heights[stack[-1]]:
                j = stack.pop()
                l = stack[-1] if stack else -1
                w = i - l - 1
                best = max(best, heights[j] * w)
            stack.append(i)

        i = len(heights)
        while stack:
            j = stack.pop()
            l = stack[-1] if stack else -1
            w = i - l - 1
            best = max(best, heights[j] * w)
        return best

