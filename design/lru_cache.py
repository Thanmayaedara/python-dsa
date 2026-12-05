# LRU Cache

# Implement LRUCache:
#   LRUCache(capacity)  capacity > 0
#   get(key)            value if the key exists, else -1. Counts as a use.
#   put(key, value)     insert or update. Counts as a use. If this goes over
#                       capacity, remove the least recently used key.
# get and put must be O(1) on average.

# Example:
# cache = LRUCache(2)
# cache.put(1, 1); cache.put(2, 2)
# cache.get(1)      -> 1
# cache.put(3, 3)   # evicts key 2
# cache.get(2)      -> -1
# cache.put(4, 4)   # evicts key 1
# cache.get(1)      -> -1
# cache.get(3)      -> 3
# cache.get(4)      -> 4

class Node:
    def __init__(self, key=0, value=0):
        self.key, self.value = key, value
        self.next = self.prev = None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.nodes = {}
        self.head = Node()
        self.tail = Node()
        self.head.next, self.tail.prev = self.tail, self.head

    def _remove(self, node):
        node.next.prev = node.prev
        node.prev.next = node.next

    def _add_latest(self, node):
        last = self.tail.prev
        last.next = node
        node.next = self.tail
        node.prev = last
        self.tail.prev = node


    def get(self, key: int) -> int:
        if key not in self.nodes:
            return -1
        node = self.nodes[key]
        self._remove(node)
        self._add_latest(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.nodes:
            self._remove(self.nodes[key])
        node = Node(key, value)
        self.nodes[key] = node
        self._add_latest(node)

        if len(self.nodes) > self.capacity:
            oldest = self.head.next
            self._remove(oldest)
            del self.nodes[oldest.key]