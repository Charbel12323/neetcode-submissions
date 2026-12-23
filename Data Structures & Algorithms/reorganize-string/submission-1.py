class Solution:
    def reorganizeString(self, s: str) -> str:
        frequency_count = Counter(s)

        max_heap = []
        for char, freq in frequency_count.items():
            heapq.heappush(max_heap, (-freq, char))
        
        results = []
        prevChar, prevFreq = "", 0


        while max_heap:
            freq, char = heapq.heappop(max_heap)

            results.append(char)
            freq += 1
            
            if prevFreq < 0:
                heapq.heappush(max_heap, (prevFreq, prevChar))

            prevChar = char
            prevFreq = freq
        
        return "".join(results) if len(results) == len(s) else ""
