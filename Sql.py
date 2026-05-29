import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# READ EXCEL FILE
# =========================
df = pd.read_excel("CleanedData.xlsx")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Convert Date column properly
df["Date"] = pd.to_datetime(df["Date"])

# =========================
# MYSQL CONNECTION
# =========================
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Password",   # Replace with your MySQL password
    database="Book_Keeping"
)

cursor = connection.cursor()

print("Connected to the database successfully!")

# =========================
# CREATE TABLE IF NOT EXISTS
# =========================
create_table_query = """
CREATE TABLE IF NOT EXISTS transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    Description VARCHAR(300),
    Amount FLOAT,
    Category VARCHAR(300),
    Date DATE
)
"""

cursor.execute(create_table_query)

# =========================
# INSERT DATA
# =========================
insert_query = """
INSERT INTO transactions
(Description, Amount, Category, Date)
VALUES (%s, %s, %s, %s)
"""

for index, row in df.iterrows():

    values = (
        row["Description"],
        float(row["Amount"]),
        row["Category"],
        row["Date"].date(),
    )

    cursor.execute(insert_query, values)

# =========================
# SAVE CHANGES
# =========================
connection.commit()

print("Data inserted successfully!")

# =========================
# READ DATA FROM MYSQL
# =========================
query = "SELECT * FROM transactions"

df_sql = pd.read_sql(query, connection)

print(df_sql.head())

# =========================
# CATEGORY SUMMARY
# =========================
summary = df_sql.groupby("Category")["Amount"].sum()
print(summary)

# =========================
# Bar Chart Visualization
# =========================
plt.figure(figsize=(10,5))

summary.plot(kind="bar")

plt.title("Total Amount by Category")
plt.xlabel("Category")
plt.ylabel("Amount")

plt.grid(True)

plt.show()

# =========================
# Pie Chart Visualization
# =========================
plt.figure(figsize=(8,8))

summary.plot(kind="pie", autopct="%1.1f%%")

plt.title("Expense Distribution")

plt.ylabel("")

plt.show()


# =========================
# CLOSE CONNECTION
# =========================
cursor.close()
connection.close()

print("Database connection closed!")
