class QueueTransactions:

    def __init__(self):
        self.queue = []

    def englue(self, transaction):
        self.queue.append(transaction)

    def unhook(self):

        if len(self.queue) > 0:
            return self.queue.pop(0)

        return None

    def its_void(self):
        return len(self.queue) == 0