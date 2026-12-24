from sortedcontainers import SortedDict

class Node:
    def __init__(self, val: int):
        self.val = val
        self.prev = None
        self.next = None

class MaxStack:
    def _add(self, node: None) -> None:
        prev = self.tail.prev
        prev.next = node
        node.prev = prev
        node.next = self.tail
        self.tail.prev = node

    def _remove(self, node: None) -> None:
        prev = node.prev
        next = node.next
        prev.next = next
        next.prev = prev
        node.prev = None
        node.next = None

    def __init__(self):
        self.head = Node(0)
        self.tail = Node(0)
        self.head.next = self.tail
        self.tail.prev = self.head

        self.sd = SortedDict()

    def push(self, x: int) -> None:
        node = Node(x)
        self._add(node)
        self.sd.setdefault(x, []).append(node)

    def pop(self) -> int:
        toRemove = self.tail.prev
        self._remove(toRemove)
        val = toRemove.val
        self.sd[val].pop()
        if not self.sd[val]:
            del self.sd[val]
        return val

    def top(self) -> int:
        return self.tail.prev.val

    def peekMax(self) -> int:
        val, _ = self.sd.peekitem(-1)
        return val

    def popMax(self) -> int:
        val, node_list = self.sd.peekitem(-1)
        node = node_list.pop()
        if not node_list:
            self.sd.popitem(-1)
        self._remove(node)
        return node.val


# Your MaxStack object will be instantiated and called as such:
# obj = MaxStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.peekMax()
# param_5 = obj.popMax()
