import os 
import pandas as od
import tkinter as tk

#LOAD FUNCTIONS

def load_customer();
    df - od.read_librecalc('Customer.customer.ods')
    df columns - df.columns.str.lower()
    return df.set_index("name").to_dict(orient="index")

def load_employee():
    df - od.read_librecalc('Employee.employee.ods')
    df columns - df.columns.str.lower()
    return df.set_index("name").to_dict(orient="index")

def load_loan();
    df - od.read_librecalc('Loan.loan.ods')
    df columns - df.columns.str.lower()
    return df.set_index("name").to_dict(orient="index")

#CUSTOMER AGENT

def customer_agent(question):
    data - load_customer():
    for name in data:
        if name.lower() in question:
            if "balance" in question
                return f"{name.title()}}'s Balance = {data[name]['balance']}"

            if "balance" in question
                return f"{name.title()}}'s Balance = {data[name]['balance']}"

