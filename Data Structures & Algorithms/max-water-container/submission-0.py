class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left=0
        right=len(heights)-1
        maxwater=0
        height=0
        while left<right:
            height=min(heights[left],heights[right])
            width=right-left
            water=height*width
            maxwater=max(maxwater,water)
            if heights[left]<heights[right]:
                left=left+1
            else:
                right=right-1
        return maxwater

        