class Registry():

    def __init__ (self):
        self.metrics = {}


    def update(self, name, value):
        if self.metrics[name] is None:
            self.metrics[name] = 0

        self.metrics[name] += value


    def snapshot(self):
        return self.metrics


