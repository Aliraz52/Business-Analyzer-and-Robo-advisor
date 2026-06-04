import tkinter as tk
from tkinter import messagebox
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from reportlab.platypus import SimpleDocTemplate, Table, Paragraph, Image
from reportlab.lib.styles import getSampleStyleSheet

# ---------------- DATA ----------------
products = []
expenses_data = {}

# ---------------- ADD PRODUCT ----------------
def add_product():
    try:
        name = entry_name.get()
        price = float(entry_price.get())
        cost = float(entry_cost.get())
        sales = int(entry_sales.get())

        products.append([name, price, cost, sales])

        messagebox.showinfo("Success", "Product Added!")

        entry_name.delete(0, tk.END)
        entry_price.delete(0, tk.END)
        entry_cost.delete(0, tk.END)
        entry_sales.delete(0, tk.END)

    except:
        messagebox.showerror("Error", "Invalid Input!")

# ---------------- SAVE EXPENSES ----------------
def set_expenses():
    try:
        expenses_data["rent"] = float(entry_rent.get())
        expenses_data["freight"] = float(entry_freight.get())
        expenses_data["salaries"] = float(entry_salaries.get())
        expenses_data["marketing"] = float(entry_marketing.get())
        expenses_data["other"] = float(entry_other.get())

        messagebox.showinfo("Success", "Expenses Saved!")

    except:
        messagebox.showerror("Error", "Invalid Expense Input!")

# ---------------- AI ADVISOR ENGINE ----------------
def generate_ai_advice(df, total_expenses, net_profit):

    advice = []

    total_revenue = df["Revenue"].sum()

    # OVERALL ANALYSIS
    if net_profit < 0:
        advice.append("❌ Overall Business LOSS mein hai")
        advice.append("💡 Strategy: Expenses reduce karo (rent, salaries, marketing)")
        advice.append("💡 Focus high profit products par shift karo")

    elif net_profit < total_revenue * 0.1:
        advice.append("⚠️ Low Profit Margin detected")
        advice.append("💡 Strategy: Price optimization + cost reduction")

    else:
        advice.append("✅ Business healthy hai but scaling required")
        advice.append("💡 Strategy: Best products ko expand karo")

    # PRODUCT LEVEL ANALYSIS
    for i, row in df.iterrows():

        if row["Profit"] <= 0:
            advice.append(f"❌ {row['Product']} LOSS product hai")
            advice.append("💡 Fix: Price increase / supplier change / bundle offer")

        elif row["Sales"] < 50:
            advice.append(f"📉 {row['Product']} low sales hai")
            advice.append("💡 Fix: Marketing boost + discount strategy")

        elif row["Profit"] < row["Revenue"] * 0.2:
            advice.append(f"⚠️ {row['Product']} low margin product hai")
            advice.append("💡 Fix: Cost reduce ya price increase")

    # EXPENSE CONTROL
    if total_expenses > total_revenue * 0.5:
        advice.append("❌ Expenses bohat zyada hain")
        advice.append("💡 Strategy: Salaries, rent aur marketing optimize karo")

    return advice

# ---------------- ANALYZE ----------------
def analyze():
    global df

    df = pd.DataFrame(products, columns=["Product", "Price", "Cost", "Sales"])

    df["Revenue"] = df["Price"] * df["Sales"]
    df["Profit"] = (df["Price"] - df["Cost"]) * df["Sales"]

    total_revenue = df["Revenue"].sum()
    total_profit = df["Profit"].sum()

    total_expenses = sum(expenses_data.values())
    net_profit = total_profit - total_expenses

    result.set(f"Revenue: {total_revenue} | Net Profit: {net_profit}")

    # ---------------- CHARTS ----------------

    plt.figure()
    plt.bar(df["Product"], df["Revenue"])
    plt.title("Revenue Chart")
    plt.xticks(rotation=45)
    plt.savefig("revenue.png")
    plt.close()

    plt.figure()
    plt.bar(df["Product"], df["Profit"])
    plt.title("Profit Chart")
    plt.xticks(rotation=45)
    plt.savefig("profit.png")
    plt.close()

    plt.figure()
    plt.bar(list(expenses_data.keys()), list(expenses_data.values()))
    plt.title("Expenses Breakdown")
    plt.xticks(rotation=45)
    plt.savefig("expenses.png")
    plt.close()

    # ---------------- ML FORECAST ----------------
    X = np.array(range(len(df))).reshape(-1, 1)
    y = df["Sales"].values

    model = LinearRegression()
    model.fit(X, y)

    future = np.array([[len(df)+1],[len(df)+2],[len(df)+3]])
    pred = model.predict(future)

    print("\n🔮 Sales Forecast:", pred)

    advice_list = generate_ai_advice(df, total_expenses, net_profit)

    generate_report(df, total_revenue, total_profit, total_expenses, net_profit, advice_list)

# ---------------- PDF REPORT ----------------
def generate_report(df, revenue, profit, expenses, net_profit, advice_list):

    pdf = SimpleDocTemplate("business_report.pdf")
    styles = getSampleStyleSheet()

    table_data = [df.columns.to_list()] + df.values.tolist()
    table = Table(table_data)

    content = []

    content.append(Paragraph("AI BUSINESS DASHBOARD REPORT", styles["Title"]))

    content.append(table)

    content.append(Paragraph(f"\nTotal Revenue: {revenue}", styles["Heading2"]))
    content.append(Paragraph(f"Total Profit: {profit}", styles["Heading2"]))
    content.append(Paragraph(f"Total Expenses: {expenses}", styles["Heading2"]))
    content.append(Paragraph(f"Net Profit: {net_profit}", styles["Heading2"]))

    # CHARTS
    content.append(Paragraph("\nRevenue Chart", styles["Heading2"]))
    content.append(Image("revenue.png", width=400, height=200))

    content.append(Paragraph("\nProfit Chart", styles["Heading2"]))
    content.append(Image("profit.png", width=400, height=200))

    content.append(Paragraph("\nExpenses Chart", styles["Heading2"]))
    content.append(Image("expenses.png", width=400, height=200))

    # AI STRATEGY SECTION
    content.append(Paragraph("\nAI BUSINESS STRATEGY", styles["Heading2"]))

    for a in advice_list:
        content.append(Paragraph("• " + a, styles["Normal"]))

    pdf.build(content)

    df.to_excel("business_data.xlsx", index=False)

    messagebox.showinfo("Done", "PDF + Excel Generated Successfully!")

# ---------------- UI ----------------
root = tk.Tk()
root.title("AI Business Dashboard (FINAL)")
root.geometry("700x850")

# PRODUCT INPUT
tk.Label(root, text="PRODUCT INPUT", font=("Arial", 12, "bold")).pack()

tk.Label(root, text="Product Name").pack()
entry_name = tk.Entry(root); entry_name.pack()

tk.Label(root, text="Price").pack()
entry_price = tk.Entry(root); entry_price.pack()

tk.Label(root, text="Cost").pack()
entry_cost = tk.Entry(root); entry_cost.pack()

tk.Label(root, text="Sales").pack()
entry_sales = tk.Entry(root); entry_sales.pack()

tk.Button(root, text="Add Product", bg="lightgreen", command=add_product).pack()

# EXPENSES
tk.Label(root, text="\nEXPENSES INPUT", font=("Arial", 12, "bold")).pack()

tk.Label(root, text="Rent").pack()
entry_rent = tk.Entry(root); entry_rent.pack()

tk.Label(root, text="Freight").pack()
entry_freight = tk.Entry(root); entry_freight.pack()

tk.Label(root, text="Salaries").pack()
entry_salaries = tk.Entry(root); entry_salaries.pack()

tk.Label(root, text="Marketing").pack()
entry_marketing = tk.Entry(root); entry_marketing.pack()

tk.Label(root, text="Other Expenses").pack()
entry_other = tk.Entry(root); entry_other.pack()

tk.Button(root, text="Save Expenses", bg="orange", command=set_expenses).pack()

# ANALYZE
tk.Button(root, text="Analyze Business", bg="lightblue", command=analyze).pack()

result = tk.StringVar()
tk.Label(root, textvariable=result, font=("Arial", 12, "bold")).pack()

root.mainloop()