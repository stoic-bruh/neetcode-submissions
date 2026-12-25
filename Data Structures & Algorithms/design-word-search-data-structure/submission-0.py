class WordDictionary:

    def __init__(self):
        self.root = {}
        

    def addWord(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node:
                node[char] = {}
            node = node[char]
        node["#"] = True
        

    def search(self, word: str) -> bool:

        def dfs(node, remaining):

            if remaining == "":
                return "#" in node

            char = remaining[0]

            if char == ".":
                for child in node:
                    if child != "#":
                        if dfs(node[child], remaining[1:]):
                            return True
                return False

            if char not in node:
                return False

            return dfs(node[char], remaining[1:])

        return dfs(self.root, word)

        
