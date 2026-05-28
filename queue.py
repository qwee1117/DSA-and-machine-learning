"""链表队列"""


class Node:
    """o"""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class Queue:
    """q"""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def enqueue(self, data):
        """enqueue"""
        node = Node(data)
        if self.head is None:
            self.head = node
            self.tail = node
            self.size += 1
            return
        node.right = self.head
        self.head = node
        self.size += 1
        return

    def dequeue(self):
        """dequeue"""
