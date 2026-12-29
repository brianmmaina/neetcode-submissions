class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        #insertion - look for insert position or append to the end
        n = len(intervals)
        for i in range(n):
            if newInterval[0] <= intervals[i][0]:
                intervals.insert(i, newInterval)
                break
        else:
            intervals.append(newInterval)

        #merging - same logic as merge interval
        merged = []

        for interval in intervals:
            if not merged or merged[-1][1] < interval[0]:
                merged.append(interval)
            else:
                merged[-1] = [merged[-1][0],max(merged[-1][1],interval[1])]
        return merged