import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Load dataset
df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv", encoding='latin1')

# clean dataset
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors = "coerce")

df = df.dropna()

df["Churn in Binary"] = df["Churn"].map({'Yes':1, 'No':0})

df.to_csv("Telco-customer-churn-cleaned.csv", index = False)

# Churn rates, retention trends and customer cohorts
churn_rate = df["Churn in Binary"].mean()
print("Churn Rate: ", round(churn_rate * 100, 2), "%")

sns.barplot(data=df, x="Contract", y= "Churn in Binary")
plt.gca().set_facecolor("#a9a9a9")
plt.gcf().set_facecolor("#a9a9a9") 
plt.title("Churn rate by contract")
plt.show()

df["Tenure Group"] = pd.cut(df["tenure"],
                            bins=[0, 6, 12, 24, 48, 72],
                            labels=["0-6", "6-12", "12-24", "24-48", "48+"])

sns.barplot(data = df, x = "Tenure Group", y= "Churn in Binary")
plt.gca().set_facecolor("#a9a9a9")
plt.gcf().set_facecolor("#a9a9a9") 
plt.title("Churn rate by Tenure")
plt.show()

sns.boxplot(data = df, x = "Churn", y = "MonthlyCharges")
plt.gca().set_facecolor("#a9a9a9")
plt.gcf().set_facecolor("#a9a9a9") 
plt.title("Monthly Charges vs Churn")
plt.show()

# Customer lifetime patterns
avg_tenure = df["tenure"].mean()
print("Average Tenure:", round(avg_tenure,2), "months")

avg_lifetime = 1 / churn_rate
print("Estimated Average Customer lifetime:", round(avg_lifetime,2), "months")

# impact on revenue
df["Revenue lost"] = df["MonthlyCharges"] * df["tenure"]

revenue_lost = df[df["Churn"] == 'Yes']["Revenue lost"].sum()

print("Total revenue lost from churned customers: R", round(revenue_lost,2))