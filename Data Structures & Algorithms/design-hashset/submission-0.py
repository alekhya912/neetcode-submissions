class MyHashSet:

    def __init__(self):
        self.size = 1000
        self.a = [[] for _ in range(self.size)]

    def hashkey(self, key):
        return key % self.size

    def add(self, key: int) -> None:
        index = self.hashkey(key)

        if key not in self.a[index]:
            self.a[index].append(key)

    def remove(self, key: int) -> None:
        index = self.hashkey(key)

        if key in self.a[index]:
            self.a[index].remove(key)

    def contains(self, key: int) -> bool:
        index = self.hashkey(key)

        return key in self.a[index]