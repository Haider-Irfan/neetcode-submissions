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
            self.head = new_node
            return -1
            
        current_node = self.head
        while current_node:
            current_node = current_node.next
            count += 1
        if index > count:
            return -1

        while current_node:
            current_node = current_node.next
            count1 += 1
            if count1 == index:
                return current_node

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

    def remove(self, index: int) -> bool:

        current = self.head
        count = 0
        count2 = 0

        if self.head is None:
            return True

        while current:
            current = current.next
            count += 1

        if index == 0:
            temp = self.head.next
            del self.head
            self.head = temp
            return True

        elif index == count:
            del current
            return True

        elif index > count:
            return False

        else:
            new_current = self.head
            while new_current:
                current_prev = new_current
                new_current = current_prev.next
                count2 += 1
                if count2 == (index):
                    temp2 = new_current.next
                    del new_current
                    current_prev.next = temp2
                return True

    def getValues(self) -> List[int]:

        current = self.head
        result = []

        while current:
            result.append(current.data)
            current = current.next
        return result
