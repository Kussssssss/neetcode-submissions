class DynamicArray:
    
    def __init__(self, capacity: int):
        self.array = [0] * capacity
        self.size = 0 
        self.capacity = capacity
        print(self.array)

    def get(self, i: int) -> int:
        return self.array[i]

    def set(self, i: int, n: int) -> None:
        self.array[i] = n
        print(self.array)

    def pushback(self, n: int) -> None:
        if self.size == self.capacity:
            self.resize()
        
        self.array[self.size] = n
        self.size += 1
        print(self.array)

    def popback(self) -> int:
        pop = self.array[self.size-1]
        self.array[self.size-1] = 0
        self.size -= 1
        print(self.array)
        return pop

    def resize(self) -> None:
        old_capacity = self.capacity
        self.capacity = old_capacity * 2
        for _ in range(old_capacity, self.capacity):
            self.array.append(0)
        
        print(self.array)

    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return self.capacity
