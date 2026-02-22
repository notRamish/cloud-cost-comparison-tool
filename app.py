from cs50 import SQL
from flask import Flask, redirect, render_template, request
from flask import jsonify

# Configure application
app = Flask(__name__)

def usd(value):
    """Format value as USD."""
    return f"${value:,.2f}"

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///data.db")

PRICING = {
    "AWS": {
        "compute": 0.046,
        "transfer": 0.09,
        "storage_tiers": [
            {"limit": 100, "rate": 0.023}, # 0-100 GB
            {"limit": 500, "rate": 0.021}, # 101-500 GB
            {"limit": None, "rate": 0.019} # 500+ GB
        ]
    },
    "Azure": {
        "compute": 0.048,
        "transfer": 0.087,
        "storage_tiers": [
            {"limit": 100, "rate": 0.020},
            {"limit": 500, "rate": 0.018},
            {"limit": None, "rate": 0.016}
        ]
    },
    "GCP": {
        "compute": 0.045,
        "transfer": 0.085,
        "storage_tiers": [
            {"limit": 100, "rate": 0.021},
            {"limit": 500, "rate": 0.019},
            {"limit": None, "rate": 0.017}
        ]
    },
}

results = {
    "AWS": {"compute_cost": 0, "storage_cost": 0, "transfer_cost": 0, "total": 0},
    "Azure": {"compute_cost": 0, "storage_cost": 0, "transfer_cost": 0, "total": 0},
    "GCP": {"compute_cost": 0, "storage_cost": 0, "transfer_cost": 0, "total": 0},
}

@app.route("/")
def index():

    # Fetching estimates from database
    estimates = db.execute(
        "SELECT * FROM estimates ORDER BY datetime DESC;")

    # Formating for webpage view
    return render_template("index.html", estimates=estimates)

@app.route("/calculate", methods=["POST"])
def calculate():
    # Retrieving form data
    instances = int(request.form.get("instances"))
    hours = float(request.form.get("hours"))
    storage_true = float(request.form.get("storage"))
    transfer = float(request.form.get("transfer"))

    if instances < 0 or hours < 0 or storage_true < 0 or transfer < 0:
        return redirect("/")

    for cloud_provider in PRICING.keys():
        rates = PRICING[cloud_provider]

        compute_cost = round(instances * hours * rates["compute"], 2)

        # Calculating storage cost based on tiered pricing
        storage_cost = 0
        storage = storage_true
        for tier in rates["storage_tiers"]:
            if tier["limit"] is None:
                storage_cost += round(storage * tier["rate"], 2)
                break
            elif storage <= tier["limit"]:
                storage_cost += round(storage * tier["rate"], 2)
                break
            else:
                if tier["limit"] == 500:
                    storage_cost += round(400 * tier["rate"], 2)
                    storage -= 400
                else:
                    storage_cost += round(tier["limit"] * tier["rate"], 2)
                    storage -= tier["limit"]

        if storage > 500:
            storage_cost += round((storage - 500) * rates["storage_tiers"][2]["rate"], 2)

        transfer_cost = round(transfer * rates["transfer"], 2)

        # Total cost calculation
        total_cost = round(compute_cost + storage_cost + transfer_cost, 2)

        # Storing for each cloud provider
        results[cloud_provider]["compute_cost"] = compute_cost
        results[cloud_provider]["storage_cost"] = storage_cost
        results[cloud_provider]["transfer_cost"] = transfer_cost
        results[cloud_provider]["total"] = total_cost

    cheapest = min(results, key=lambda k: results[k]["total"])
    print(f"Cheapest cloud provider: {cheapest} with total cost: {results[cheapest]}")

    # Updating database with best estimate
    db.execute(
        "INSERT INTO estimates (cloud_provider, compute_cost, storage_cost, transfer_cost, total, datetime) VALUES (?, ?, ?, ?, ?, datetime('now'))",
                cheapest, results[cheapest]["compute_cost"], results[cheapest]["storage_cost"], results[cheapest]["transfer_cost"], results[cheapest]["total"])

    return render_template("results.html", results=results, cheapest=cheapest)

@app.route("/delete", methods=["POST"])
def delete():
    id = request.form.get("id")
    db.execute("DELETE FROM estimates WHERE id = ?", id)
    return jsonify({"success": True})
