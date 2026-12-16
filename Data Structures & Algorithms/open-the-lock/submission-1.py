class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        """
        Return the minimum number of turns required to open the lock
        return -1 if you can;t open the lock

        We know that if the target is in deadens we can return -1
        I'm assuming we would need to turn each lock consecutively
        Since we are looking for the minimum number of turns, we can use BFS
        We initalize teh queue with the digits 0000
        for each digit, we would turn the lock once. If it's in the deadends we return -1, if it's not then we add it to the queue
        """
        
        deadends = set(deadends)
        queue = deque(["0000"])
        numOfTurns = 0
        visited = {"0000"}
        if "0000" in deadends:
            return -1
        while queue:
            for _ in range(len(queue)):
                code = queue.popleft()

                if code == target:
                    return numOfTurns
                
                for i, digit in enumerate(code):
                    for direction in [-1,1]:
                        newDigit = (int(digit) + direction) % 10

                        newCode = (
                            code[:i] + str(newDigit) + code[i+1:]
                        )

                        if newCode in deadends or newCode in visited:
                            continue
                        
                        visited.add(newCode)
                        queue.append(newCode)
            numOfTurns += 1
        
        return -1

