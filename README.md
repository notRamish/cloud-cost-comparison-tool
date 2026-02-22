# Cloud Cost Comparison Tool
## Demo Video: https://youtu.be/kedJAHApHrc

**A tiered cloud cost estimator and comparison engine built with Flask and SQLite.**

This web application allows users to estimate and compare monthly infrastructure costs across major cloud providers (AWS, Azure, and GCP) based on user-specified compute, storage, and data transfer usage. The app highlights the most cost-effective provider and persists the cheapest result in a database, with support for asynchronous deletion.

---

## 🧠 Features

* **Multi-Provider Pricing:** Calculates costs for AWS, Azure, and GCP.
* **Tiered Storage Pricing:** Applies tiered pricing to storage (tier 1, tier 2, tier 3).
* **Multi-Instance Compute:** Supports multiple compute instances and hours per instance.
* **Cheapest Provider Detection:** Determines and highlights the lowest total cost.
* **Database History:** Stores only the cheapest result per calculation.
* **AJAX Deletion:** Removes history entries without reloading the page.
* **Clean UI:** Results page with formatted currency and comparison table.
* **Custom Jinja Filter:** Displays all currency values uniformly in USD.

---

## 🧾 Getting Started

### Prerequisites

Make sure you have:

* Python 3.x
* Flask
* CS50 Library for SQL

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🏗 Project Structure

```
project/
├── app.py
├── data.db
├── static/
│   └── (static assets)
├── templates/
│   ├── layout.html
│   ├── index.html
│   ├── results.html
│   └── ...
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run

In the project directory, run:

```bash
flask run
```

Open your browser and go to:

```
http://127.0.0.1:5000
```

---

## 🛠 How It Works

1. **User Input:** The homepage includes a form for:

   * Number of compute instances
   * Hours per instance
   * Storage in GB
   * Data transfer in GB

2. **Cost Calculation:**
   The backend computes:

   * Compute costs (instances × hours × rate)
   * Tiered storage costs
   * Transfer costs

3. **Provider Comparison:**
   Costs are calculated for each provider and totaled. The cheapest provider is detected and highlighted.

4. **Database Behavior:**
   The app stores the cheapest result in `estimates` table and displays it on the homepage.

5. **AJAX Deletion:**
   Clicking “Delete” on a history entry removes it via JavaScript without full page reload.

---

## 📈 Future Improvements

This can be extended to:

* Accept regional pricing variations
* Add persistent user sessions/accounts
* Support more cloud providers
* Cloud deployment with Docker/AWS/GCP

---

## ✨ Credits

Built as a final project for
**Harvard’s CS50 Introduction to Computer Science**
