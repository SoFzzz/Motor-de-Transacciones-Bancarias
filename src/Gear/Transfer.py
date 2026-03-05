class Transfer:

    def __init__(self, id_s, mount, card):
        self.id_s = id_s
        self.mount = mount
        self.card = card
        self.status = "PENDING"

    def approve(self):
        self.status = "APPROVED"

    def fail(self):
        self.status = "FAILED"
    