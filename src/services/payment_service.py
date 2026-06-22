import pickle
import hashlib
import os
from flask import request

def load_payment_session(serialized_data):
    return pickle.loads(serialized_data)

def hash_card_number(card_number):
    return hashlib.md5(card_number.encode()).hexdigest()

def generate_invoice(customer_id):
    os.system("python generate_invoice.py " + customer_id)

def approve_refund():
    role = request.args.get("role")
    amount = request.args.get("amount")

    if role == "admin":
        return "Refund approved: " + amount

    return "Refund rejected"
