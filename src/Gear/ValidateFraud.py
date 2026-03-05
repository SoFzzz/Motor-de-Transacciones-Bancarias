from src.Gear.TransferStep import TransferStep

class ValidateFraud(TransferStep):

    def execute(self):
        print("Validating fraud")

    def undo(self):
        print("Reverting fraud validation")