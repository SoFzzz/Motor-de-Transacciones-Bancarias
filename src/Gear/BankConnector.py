import random

class BankConnector:

    @staticmethod
    def charge(transaction):
        print(f"Processing transaction: {transaction}")

        if random.random() < 0.8:
            return True
        raise Exception("Bank rejected the transaction")

