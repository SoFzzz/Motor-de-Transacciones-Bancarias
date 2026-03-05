class Engine:

    def __init__(self):
        self.stack = []

    def execute(self, steps):

        try:
            for step in steps:
                step.execute()
                self.stack.append(step)

        except Exception as error:
            print("ERROR:", error)
            self.roll_back()

    def roll_back(self):

        while self.stack:
            step = self.stack.pop()
            step.undo()