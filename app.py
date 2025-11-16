from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Temporary storage for bills
bills_list = []

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/add_bill', methods=['POST'])
def add_bill():
    customer_name = request.form['customer_name']
    item = request.form['item']
    quantity = int(request.form['quantity'])
    price = float(request.form['price'])
    total = quantity * price

    bill = {
        "id": len(bills_list) + 1,
        "customer_name": customer_name,
        "item": item,
        "quantity": quantity,
        "price": price,
        "total": total
    }
    bills_list.append(bill)
    return redirect('/bills')

@app.route('/bills')
def bills():
    return render_template("bills.html", bills=bills_list)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
