class FailList:
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.register = []

    def registration(self, transaction, error):
        data = {"ts": transaction.id_s, "error": error}

        if len(self.register) < self.capacity:
            self.register.append(data)
        else:
            self.register.pop(0)
            self.register.append(data)