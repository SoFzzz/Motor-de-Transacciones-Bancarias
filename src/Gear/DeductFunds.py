from src.Gear.TransferStep import TransferStep

class DeductFunds(TransferStep):

    def __init__(self, amount):
        self.amount = amount

    def execute(self):
        print(f"Deducting {self.amount}")

    def undo(self):
        print("Reverting deduction")