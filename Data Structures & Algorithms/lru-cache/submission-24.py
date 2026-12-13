class Node:
    def __init__(self, key, val):           # Fix 1: store key and value
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity             # Fix 2: save capacity
        self.nodes = {}                      # key -> Node
        self.left = Node(0, 0)               # Fix 2: keep dummies on self
        self.right = Node(0, 0)              #   left side = oldest, right side = newest
        self.left.next = self.right
        self.right.prev = self.left

    def insert(self, node):                  # Fix 3: add self
        # put node just before the right dummy (newest spot)
        last = self.right.prev
        last.next = node
        node.prev = last
        node.next = self.right               # was missing: node must point to right
        self.right.prev = node

    def remove(self, node):                  # Fix 3: add self
        before, after = node.prev, node.next
        before.next = after
        after.prev = before

    def get(self, key: int) -> int:
        if key not in self.nodes:            # Fix 4: missing key
            return -1
        node = self.nodes[key]
        self.remove(node)                    # Fix 4: remove first...
        self.insert(node)                    # ...then insert at newest end
        return node.val                      # Fix 4: return value, not node

    def put(self, key: int, value: int) -> None:
        if key in self.nodes:
            self.remove(self.nodes[key])     # unlink the old node
        node = Node(key, value)              # Fix 5: actually create the node
        self.nodes[key] = node               # Fix 5: add it to the dict
        self.insert(node)

        if len(self.nodes) > self.capacity:  # Fix 5: len() replaces count; > not <=
            oldest = self.left.next          # Fix 5: left dummy, not self.first
            self.remove(oldest)
            del self.nodes[oldest.key]       # Fix 5: also drop it from the dict