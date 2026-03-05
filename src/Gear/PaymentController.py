from  src.Gear.BankConnector import BankConnector
from src.Gear.ProcessorWorker import ProcessorWorker
from src.Gear.QueueTransactions import QueueTransactions
from src.Gear.FailList import FailList
from src.Gear.Transfer import Transfer


class PaymentController:

    def __init__(self):
        self.queue = QueueTransactions()
        self.audit_log = FailList()
        self.bank = BankConnector()

        self.worker = ProcessorWorker(
            self.queue,
            self.bank,
            self.audit_log
        )

    def create_payment(self, id_s, amount, card):
        ts = Transfer(id_s, amount, card)

        self.queue.englue(ts)

        return ts

    def process_payments(self):

        self.worker.process()