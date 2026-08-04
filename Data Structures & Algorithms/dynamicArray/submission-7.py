class DynamicArray:
    arr=[None]
    capacity=0
    size=0
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        if(capacity>0):
            self.arr = [None] * capacity
        else:
            return "error"


    def get(self, i: int) -> int:
        if ( i>=0 and i < self.size):
            return self.arr[i]


    def set(self, i: int, n: int) -> 0:
        if ( i >= 0 and i < self.size):
            self.arr[i]=n


    def pushback(self, n: int) -> 0:
        if(self.size == self.capacity):
            self.resize()

        self.arr[self.size] = n
        self.size += 1


    def popback(self) -> int:
        self.size -= 1
        return self.arr.pop(self.size)
 

    def resize(self) -> 0:
        self.capacity *= 2
        new_arr = [0] * self.capacity

        for i in range(len(self.arr)):
            new_arr[i]= self.arr[i]

        self.arr = new_arr



    def getSize(self) -> int:
        return self.size
        
    
    def getCapacity(self) -> int:
        return self.capacity


