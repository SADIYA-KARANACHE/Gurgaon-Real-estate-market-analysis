import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data.csv")
print(df.head())
print(df.columns.tolist())

#checking data
print(df.info())

#data cleaning
#column name standardization
df.columns= df.columns.str.strip().str.lower().str.replace(' ', '_')
print(df.columns.tolist())
df = df.drop_duplicates()

#numerical column cleaning
df["price"] = df["price"].astype(str).str.replace(",","").astype(float)
df["area"] = df["area"].astype(str).str.replace(",","").astype(int)
df["rate_per_sqft"] = df["rate_per_sqft"].astype(str).str.replace(",","").astype(int)

#categorical column cleaning
df["status"] = df["status"].str.strip().str.lower()

df["rera_approval"] = df["rera_approval"].str.strip().str.lower().map({"approved by rera": True, "not approved by rera": False})

df["flat_type"] = df["flat_type"].str.strip().str.lower()

df= df.drop_duplicates()


#question 1: Which is the costliest flat in the dataset?

costliest_flat = df.loc[df["price"].idxmax()]
print(costliest_flat)

#print costliest flat as sentence 
print(f"The costliest flat is a {costliest_flat['flat_type']} located in {costliest_flat['locality']} with a price of {costliest_flat['price']}.")

#Which locality has the highest average price?
highest_avg_price_locality = df.groupby('locality')['price'].mean().idxmax()
print(f"The locality with the highest average price is {highest_avg_price_locality}.")

#Which locality has the highest rate per square foot?
highest_rate_per_sqft_locality = df.groupby('locality')['rate_per_sqft'].mean().idxmax()
print(f"The locality with the highest rate per square foot is {highest_rate_per_sqft_locality}.")

#Do ready-to-move properties cost more than under-construction properties?

avg_price_ready_to_move = df[df['status'] == 'ready to move']['price'].mean()

avg_price_under_construction = df[df['status'] == 'under construction']['price'].mean()

if(avg_price_ready_to_move > avg_price_under_construction):
    print("Ready-to-move properties cost more than under-construction properties.")
else:    print("Under-construction properties cost more than ready-to-move properties.")



#Do RERA-approved properties command a price premium?
avg_price_rera_approved = df[df['rera_approval'] == True]['price'].mean()
avg_price_rera_not_approved = df[df['rera_approval'] == False]['price'].mean()

if(avg_price_rera_approved > avg_price_rera_not_approved):
    print("RERA-approved properties command a price premium.")
else:
    print("RERA-approved properties do not command a price premium.")

#How does area (sqft) impact property price?
sns.scatterplot(x='area', y='price', data=df)
plt.title('Area vs Price')    
plt.show()

#Which BHK configuration is the most expensive on average?
avg_price_by_bhk = df.groupby('bhk_count')['price'].mean().idxmax()
print(f"The most expensive BHK configuration on average is {avg_price_by_bhk}.")

#Which property type (Apartment, Floor, Plot) is the costliest?
avg_price_by_property_type = df.groupby('property_type')['price'].mean().idxmax()
print(f"The costliest property type on average is {avg_price_by_property_type}.")

#Do certain builders or companies consistently price higher?
avg_price_by_builder = df.groupby('company_name')['price'].mean().idxmax()
print(f"The builder with the highest average price is {avg_price_by_builder}.")

#Are larger homes always more expensive per square foot?
sns.scatterplot(x='area', y='rate_per_sqft', data=df)
plt.title('Area vs Rate per Square Foot')
plt.show()

