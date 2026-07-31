from flask import Flask, render_template, request
import json
from datetime import datetime

app = Flask(__name__)


# Read JSON data
def read_json(filename):
    with open(filename, "r") as file:
        return json.load(file)


# Write JSON data
def write_json(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)



# Home page
@app.route("/")
def index():
    return render_template("index.html")



# Dashboard page
@app.route("/dashboard")
def dashboard():

    products = read_json("products.json")
    customers = read_json("customers.json")
    bills = read_json("bills.json")

    return render_template(
        "dashboard.html",
        products=len(products),
        customers=len(customers),
        bills=len(bills)
    )



# Product management page
@app.route("/product")
def product():

    products = read_json("products.json")

    return render_template(
        "product.html",
        products=products
    )



# Add product
@app.route("/add_product", methods=["POST"])
def add_product():

    products = read_json("products.json")


    new_product = {

        "id": request.form["id"],
        "barcode": request.form["barcode"],
        "name": request.form["name"],
        "category": request.form["category"],
        "price": request.form["price"],
        "stock": request.form["stock"]

    }


    products.append(new_product)

    write_json("products.json", products)


    return render_template(
        "product.html",
        products=products
    )



# Customer page
@app.route("/customer")
def customer():

    customers = read_json("customers.json")

    return render_template(
        "customer.html",
        customers=customers
    )



# Add customer
@app.route("/add_customer", methods=["POST"])
def add_customer():

    customers = read_json("customers.json")


    new_customer = {

        "name": request.form["name"],
        "mobile": request.form["mobile"],
        "email": request.form["email"]

    }


    customers.append(new_customer)

    write_json("customers.json", customers)


    return render_template(
        "customer.html",
        customers=customers
    )



# Billing page
@app.route("/billing")
def billing():

    products = read_json("products.json")

    return render_template(
        "billing.html",
        products=products
    )



# Generate bill
@app.route("/generate_bill", methods=["POST"])
def generate_bill():


    customer = request.form["customer"]

    product = request.form["product"]

    quantity = int(request.form["quantity"])

    amount = float(request.form["amount"])

    payment = request.form["payment"]



    # Tax and discount calculation

    tax = amount * 0.05

    discount = amount * 0.10


    final_amount = amount + tax - discount



    bill = {

        "date": str(datetime.now()),

        "customer": customer,

        "product": product,

        "quantity": quantity,

        "payment": payment,

        "amount": round(final_amount,2)

    }



    bills = read_json("bills.json")

    bills.append(bill)

    write_json("bills.json", bills)



    return render_template(
        "success.html",
        bill=bill
    )



if __name__ == "__main__":

    app.run(debug=True)