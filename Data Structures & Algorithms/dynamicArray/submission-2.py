class DynamicArray:
    arr=['']
    capacity=0
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        if(capacity>0):
            arr = [None] * capacity
        else:
            return "error"


    def get(self, i: int) -> int:
        if ( i>=0 and i < len(self.arr)):
            return arr[i]


    def set(self, i: int, n: int) -> None:
        if ( i>=0 and i < len(self.arr)):
            arr[i]=n


    def pushback(self, n: int) -> None:
        if(len(self.arr)==self.capacity):
            self.resize()

        self.arr.append(n)


    def popback(self) -> int:
        return arr.pop(-1)
 

    def resize(self) -> None:
        self.capacity *= 2
        new_arr = [0] * self.capacity

        for i in range(self.capacity):
            new_arr[i]= self.arr[i]

        self.arr = new_arr



    def getSize(self) -> int:
        return len(self.arr)
        
    
    def getCapacity(self) -> int:
        return self.capacity


