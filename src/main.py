import sys
import tkinter as tk
from tkinter import messagebox
from tkinter.scrolledtext import ScrolledText
import threading
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.Gear.PaymentController import PaymentController
from src.Gear.Card import Card

class RedirectText:
    """Redirects stdout to a Tkinter ScrolledText widget to display logs"""
    def __init__(self, text_widget):
        self.text_widget = text_widget

    def write(self, string):
        self.text_widget.insert(tk.END, string)
        self.text_widget.see(tk.END)
        
    def flush(self):
        pass

class PaymentGatewayApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Payment Gateway Simulator")
        self.root.geometry("600x650")
        
        self.controller = PaymentController()
        
        self.create_widgets()

    def create_widgets(self):
        title_label = tk.Label(self.root, text="Payment Gateway", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)

        form_frame = tk.Frame(self.root, padx=20, pady=10)
        form_frame.pack(fill=tk.X)

        tk.Label(form_frame, text="Transaction ID:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.entry_tx_id = tk.Entry(form_frame, width=35)
        self.entry_tx_id.grid(row=0, column=1, pady=5, padx=10)

        tk.Label(form_frame, text="Amount ($):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.entry_amount = tk.Entry(form_frame, width=35)
        self.entry_amount.grid(row=1, column=1, pady=5, padx=10)

        tk.Label(form_frame, text="Card Number (16 digits):").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.entry_card_number = tk.Entry(form_frame, width=35)
        self.entry_card_number.grid(row=2, column=1, pady=5, padx=10)

        tk.Label(form_frame, text="Expiration Date (MM/YY):").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.entry_expiration = tk.Entry(form_frame, width=35)
        self.entry_expiration.grid(row=3, column=1, pady=5, padx=10)

        tk.Label(form_frame, text="CVV:").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.entry_cvv = tk.Entry(form_frame, width=35)
        self.entry_cvv.grid(row=4, column=1, pady=5, padx=10)

        # Buttons
        btn_frame = tk.Frame(self.root, pady=10)
        btn_frame.pack(fill=tk.X)

        tk.Button(btn_frame, text="Create Payment", command=self.create_payment, width=20, bg="#add8e6", font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=40)
        tk.Button(btn_frame, text="Process Payments", command=self.process_payments, width=20, bg="#90ee90", font=("Arial", 10, "bold")).pack(side=tk.RIGHT, padx=40)

        # Logs Frame
        log_frame = tk.Frame(self.root, padx=20, pady=10)
        log_frame.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(log_frame, text="Transaction Console:", font=("Arial", 10, "bold")).pack(anchor=tk.W)
        self.log_text = ScrolledText(log_frame, state=tk.NORMAL, height=18, bg="#2b2b2b", fg="#ffffff", font=("Courier", 9))
        self.log_text.pack(fill=tk.BOTH, expand=True, pady=5)

        # Redirect standard output / error to the Text widget
        sys.stdout = RedirectText(self.log_text)
        sys.stderr = RedirectText(self.log_text)

        print("--- Payment Gateway Simulator Started ---")
        print("Waiting for transactions...")

    def create_payment(self):
        tx_id = self.entry_tx_id.get().strip()
        amount_str = self.entry_amount.get().strip()
        card_number = self.entry_card_number.get().strip()
        expiration = self.entry_expiration.get().strip()
        cvv = self.entry_cvv.get().strip()

        if not all([tx_id, amount_str, card_number, expiration, cvv]):
            messagebox.showerror("Error", "All fields are required.")
            return

        try:
            amount = float(amount_str)
        except ValueError:
            messagebox.showerror("Error", "Amount must be a numeric value.")
            return

        card = Card(card_number, expiration, cvv)
        if not card.validate_format():
            messagebox.showwarning("Warning", "Card number must have exactly 16 digits.")
            return

        # Add payment to controller's queue
        self.controller.create_payment(tx_id, amount, card)
        print(f"\n[+] Payment '{tx_id}' queued successfully (Amount: ${amount})")

        # Automatically clear entries for convenience
        self.entry_tx_id.delete(0, tk.END)
        self.entry_amount.delete(0, tk.END)
        self.entry_card_number.delete(0, tk.END)
        self.entry_expiration.delete(0, tk.END)
        self.entry_cvv.delete(0, tk.END)
        
        # Bring focus back to ID
        self.entry_tx_id.focus_set()

    def process_payments(self):
        if self.controller.queue.its_void():
            messagebox.showinfo("Information", "No pending payments to process.")
            return

        def run_processing():
            print("\n*** Starting Queue Processing ***")
            self.controller.process_payments()
            print("*** Processing Finished ***\n")

        # Run in a separate thread to prevent UI freezing
        threading.Thread(target=run_processing, daemon=True).start()

if __name__ == "__main__":
    root = tk.Tk()
    app = PaymentGatewayApp(root)
    root.mainloop()
