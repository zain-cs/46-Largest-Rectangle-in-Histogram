# Implementation of Largest Rectangle in Histogram in Python
def largestRectangleArea(heights):
    """
    Function to calculate the largest rectangle area in a histogram.
    Uses Monotonic Stack approach.
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = []  # will store indices of bars in increasing order
    max_area = 0
    heights.append(0)  # add a dummy bar of height 0 to flush out remaining stack

    for i, h in enumerate(heights):
        # while stack not empty and current height < top of stack height
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]  # height of the rectangle
            # if stack empty, width = i
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)

    heights.pop()  # remove dummy bar
    return max_area
print(largestRectangleArea([2,1,5,6,2,3]))  # Output: 10
print(largestRectangleArea([2,4]))          # Output: 4
print(largestRectangleArea([6,2,5,4,5,1,6])) # Output: 12
