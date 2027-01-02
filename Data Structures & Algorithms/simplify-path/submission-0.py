class Solution:
    def simplifyPath(self, path: str) -> str:
        """
        Multiple consecutive slashes are treated as a single dash
        "..."/"...." Are valid directories or file names

        Im given a path, clean it up and return it

        path = "/neetcode/practice/courses"
        cleanPath = "/neetcode/practice/courses

        Solution)
        We can use a stack. Each directory/file name we find we push to the stack, if we ever encounter ../ we pop from the stack
        """

        stack = []
        parts = path.split("/")
        results = []

        for part in parts:
            if not part or part == ".":
                continue
            
            if part == "..":
                if stack:
                    stack.pop()
            else:
                stack.append(part)
        
        return "/" + "/".join(stack)
            