class Gauge():
    def __init__(self, name: str, description: str):
        self.name = name
        self.value = 0
        self.description = description


    def increment(self, value):
        if value < 0: 
            print("Cannot increment negative values in counter")
            return
        self.value += value

    
    def decrement(self, value):
        self.value -= value


    def set(self, value):
        self.value = value
