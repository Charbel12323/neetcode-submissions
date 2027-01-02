class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        """
        an array equations and an array of values
        each value i is the equation Ai/Bi

        An array of queries, where each query represent the jth query
        Return the answers to all quieries. If you cant return -1 for the queries that cant be solved

        Edge cases:
        There might be a letter in the query that doesnt exist, just return -1
        No dividion by 0 assumption

        IM assuming that each letter has a fixed value
        So if we can connect them

        equations = [["a","b"]], values = [0.5], queries = [["a","b"],["b","a"]]
        return [0.5, 2]

        How would we represent each letter to its value?
        Use ratios

        """

        graph = defaultdict(list)

        for i in range(len(equations)):
            a, b = equations[i]
            value = values[i]
            graph[a].append((b,value))
            graph[b].append((a, 1/value))
        
        def dfs(node, target, product, visited):
            if node == target:
                return product
            
            visited.add(node)

            for neighbor, weight in graph[node]:
                if neighbor not in visited:
                    result = dfs(neighbor, target, product * weight, visited)
                    if result != -1:
                        return result
            
            return -1


        results = []
        for start, end in queries:
            if start not in graph or end not in graph:
                results.append(-1.0)
            else:
                results.append(dfs(start,end,1,set()))

        return results