class Node:
    def __init__(self, val):
        self.data = val
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def get(self, index: int) -> int:
        count = 0

        if self.head is None:
            return -1

        if index == 0:
            return self.head.data

        current_node = self.head

        while current_node:
            current_node = current_node.next
            count += 1
            if count == index:
                return current_node.Node(data)
        return -1

    def insertHead(self, val: int) -> None:

        new_node = Node(val)
        new_node.next = self.head
        self.head = new_node

    def insertTail(self, val: int) -> None:

        new_node = Node(val)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def remove(self, index: int) -> bool:   # Case 1: empty list
        if self.head is None:
            return False

    # Case 2: remove head
        if index == 0:
            self.head = self.head.next
            return True

    # Traverse to node just before the target
        current = self.head
        count = 0

        while current and current.next:
            if count == index - 1:
                current.next = current.next.next
                return True
            current = current.next
            count += 1

        # Index out of bounds
        return False

    def getValues(self) -> List[int]:

        current = self.head
        result = []

        while current:
            result.append(current.data)
            current = current.next
        return result
