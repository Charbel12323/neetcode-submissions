class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        indegrees = [0] * numCourses
        preRequisuites = defaultdict(set) # Key -> Value where key is course and value are pre requieists
        adjacenyList = defaultdict(list)

        for preReq, course in prerequisites:
            adjacenyList[preReq].append(course)
            indegrees[course] += 1
        
        queue = deque()

        for course in range(numCourses):
            if indegrees[course] == 0:
                queue.append(course)
        
        while queue:
            course = queue.popleft()

            for neighbour in adjacenyList[course]:
                indegrees[neighbour] -= 1
                preRequisuites[neighbour].add(course)
                preRequisuites[neighbour].update(preRequisuites[course])

                if indegrees[neighbour] == 0:
                    queue.append(neighbour)
        
        results = []

        for preReq, course in queries:
            if preReq in preRequisuites[course]:
                results.append(True)
            else:
                results.append(False)
        
        return results
        