class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        """
        Each element is a list of strings
        first element is the name, all the rest are emails representing emails of that account

        We would like to merge these account
        Accounts belong to the same person if there is some common email in both accounts
        Could be same name or different name



        If they have the same name and share one of the emails then we need to merge those accouts
        If they have different names but same email then we dont merge them

        Return [name, List of emails in sorted order]
        Accounts can be returned in any order
        


        Solution:

        Itereate through each account. For each account we would get the name and iterate through all other accounts. For each other account we will check if the name is equal to the current name, if it is iterate throught the amils and check if any if them exist. If they do merge both accounts.
        Time Complexity - O(n^2) where n is the number of accoutns
        Space Complexity - O(n)

        Optimal Solution:
        1) Build a graph
        2) Each node will be the user, and its children will be the emails
        THen we iterate through each account and update the children
        When we get a matching name. We check if any of the emails exist with that account if so, update the current account node. If not then create a new node using the same name

        Once we have built the graph we are going ot iterate through it building the reuslts
        """

        graph = defaultdict(list)
        emailToName = {}

        for account in accounts:
            name = account[0]
            firstEmail = account[1]

            emailToName[firstEmail] = name
            graph[firstEmail]

            for email in account[2:]:
                emailToName[email] = name

                graph[firstEmail].append(email)
                graph[email].append(firstEmail)
        
        visited_set = set()
        results = []
        def dfs(email, emails):
            visited_set.add(email)
            emails.append(email)

            for neighbor in graph[email]:
                if neighbor not in visited_set:
                    dfs(neighbor, emails)
        
        for email in graph:
            if email not in visited_set:
                emails = []
                dfs(email, emails)
                results.append([emailToName[email]] + sorted(emails))

        return results
