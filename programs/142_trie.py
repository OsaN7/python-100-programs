class Trie:
    def __init__(self):
        self.root = {}

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = True

    def _find(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node:
                return None
            node = node[ch]
        return node

    def search(self, word):
        node = self._find(word)
        return bool(node and "$" in node)

    def starts_with(self, prefix):
        return self._find(prefix) is not None

    def suggest(self, prefix):
        node = self._find(prefix)
        results = []

        def walk(current, path):
            for ch, child in current.items():
                if ch == "$":
                    results.append(prefix + path)
                else:
                    walk(child, path + ch)

        if node:
            walk(node, "")
        return sorted(results)

trie = Trie()
for word in ["car", "card", "care", "cat", "dog"]:
    trie.insert(word)
print(trie.search("car"), trie.search("ca"), trie.starts_with("ca"))
print(trie.suggest("car"))
