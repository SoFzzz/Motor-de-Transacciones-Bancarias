class ProcessorWorker:

    def __init__(self, queue, bank, audit_log):
        self.queue = queue
        self.bank = bank
        self.audit_log = audit_log

    def process(self):
        while not self.queue.its_void():
            ts = self.queue.unhook()

            try:
                self.bank.charge(ts)

                ts.approve()
                print("Payment approved")

            except Exception as e:
                ts.fail()
                self.audit_log.registration(ts, str(e))

                print("Payment failed")