class MyHashMap:

    def __init__(self):
        self.a={}

    def put(self, key: int, value: int) -> None:
        self.a[key]=value

    def get(self, key: int) -> int:
        if key in self.a:
            return self.a[key]
        return -1

    def remove(self, key: int) -> None:
        self.a.pop(key,None)
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)