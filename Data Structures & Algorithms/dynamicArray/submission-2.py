class DynamicArray:
    
    def __init__(self, capacity: int):
        self.length = 0
        self.capacity = capacity
        self.data = []


    def get(self, i: int) -> int:
        return self.data[i]


    def set(self, i: int, n: int) -> None:
        self.data[i] = n


    def pushback(self, n: int) -> None:
        if self.length == self.capacity: self.resize()

        self.data.append(n)
        self.length+=1


    def popback(self) -> int:
        self.length -=1
        return self.data[self.length]
        
 

    def resize(self) -> None:
        print("Before " , self.capacity)
        self.capacity *=2
        print("After " , self.capacity)


    def getSize(self) -> int:
        return self.length
        
    
    def getCapacity(self) -> int:
        return self.capacity
