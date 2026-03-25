class Counter:

    def __init__ (self, name, description):
        self.name = name
        self.description = description
        self.value = 0


    def increment(self, value):
        if value < 0:
            raise ValueError("Cannot increment with negative")
        self.value += value
