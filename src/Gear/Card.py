class Card:

    def __init__(self, number, expiration, cvv):
        self.number = number
        self.expiration = expiration
        self.cvv = cvv

    def validate_format(self):
        return len(self.number) == 16