
''' ====================================
1) Store customer orders
========================================'''
# creating a list customer names
customer_names = ["Pradeep", "Parker", "Jakob", "Anil", "Ethan", "Pandu"]

# creating customers order details as tuples in a list
customer_orders = [
    ("Pradeep", "Macbook air", 1800.50),
    ("Parker", "Macbook pro", 3000.00),
    ("Pandu", "Dell Allenware", 2000.00),
    ("Jakob", "Tablet", 750.75),
    ("Jakob", "Shirt", 150.75),
    ("Anil", "Headphones", 80.25),
    ("Anil", "Jeans", 50.45),
    ("Ethan", "Smartwatch", 200.00)
]

# creating a dictionary to map customer names to their orders
customer_order_dict = {name: order for name, order, price in customer_orders}
print("\nCustomer Order Dictionary:") 
print(customer_order_dict)

'''  ====================================
2) Classify products by Category
========================================'''
# use a dictionary to map each product to its category 
product_categories = {
    "Macbook air": "Electronics",
    "Macbook pro": "Electronics",
    "Dell Allenware": "Gaming Computers",
    "Tablet": "Electronics",
    "Headphones": "Accessories",
    "Smartwatch": "Wearables",
    "Jeans": "Clothing",
    "Shirt": "Clothing"
}

# create a set of uniique product categories
unique_categories = set(product_categories.values())
''' displaying availabe proeduct categories '''
print("\nUnique Product Categories:")
print(unique_categories)
'''  ====================================
3) Analyxe customer orders 
========================================'''
# use a Loop to calculate total amount spent by each customer 
total_spent = {}
for name, order, price in customer_orders:
    total_spent[name] = price  
print(f"\nTotal Amount Spent by Each Customer: {total_spent}")

# classify 100 and above as high value customers
high_value_customers = [name for name, amount in total_spent.items() if amount >= 100]

#classify betwwen 50 and 100 as medium value customers
medium_value_customers = [name for name, amount in total_spent.items() if 50 <= amount < 1000]

#classify below 50 as low value customers
low_value_customers = [name for name, amount in total_spent.items() if amount < 50]
print(f"\nHigh Value Customers: {high_value_customers}")
print(f"\nMedium Value Customers: {medium_value_customers}")
print(f"\nLow Value Customers:  {low_value_customers}")

''' ========================================
4) Generate business insights 
========================================'''
# calculate total revenue per product categoty and store in a dictionary
revenue_per_category = {}
for name, order, price in customer_orders:
    category = product_categories[order]
    if category in revenue_per_category:
        revenue_per_category[category] += price
    else:
        revenue_per_category[category] = price
print(f"\nTotal Revenue per Product Category: {revenue_per_category}")
# Extract unique products from all orders using a set
unique_products = set(order for name, order, price in customer_orders)
# use a list comprehension to create a list ofcustomers who purchased electronics
electronics_customers = [name for name, order, price in customer_orders if product_categories[order] == "Electronics"]
print(f"\nCustomers who purchased Electronics:  {electronics_customers}")

# identify the three highest spending customers using sorting
top_spenders = sorted(total_spent.items(), key=lambda x: x[1], reverse=True)[:3]            
print(f"\nTop 3 Highest Spending Customers: {top_spenders}")

''' ========================================
5) ORGANIZE AND DISPLAY DATA 
========================================'''
# print asummary of each customers total spending and their classification
for name in customer_names:
    amount = total_spent.get(name, 0)
    if name in high_value_customers:
        classification = "High Value"
    elif name in medium_value_customers:
        classification = "Medium Value"
    else:
        classification = "Low Value"
    print(f"\nCustomer: {name}, Total Spent: ${amount:.2f}, Classification: {classification}")

# use ste operatons to find customers who purchased from multiple categories
customer_categories = {}
for name, order, price in customer_orders:
    category = product_categories[order]
    if name in customer_categories:
        customer_categories[name].add(category)
    else:
        customer_categories[name] = {category}
multi_category_customers = [name for name, categories in customer_categories.items() if len(categories) > 1]
print(f"\nCustomers who purchased from multiple categories: {multi_category_customers}")

# identify common customers who bought both electronics and clothing
electronics_and_clothing_customers = [name for name, categories in customer_categories.items() if "Electronics" in categories and "Clothing" in categories]
print(f"\nCustomers who bought both Electronics and Clothing: {electronics_and_clothing_customers}")

''' ========================================
5) Result
========================================'''
# Generate report sumarri customer classifications, total sales per category, and key insights about purchase behavior
print("\n--- Business Insights Report ---")
print("\nCustomer Classifications:")
for name in customer_names:
    amount = total_spent.get(name, 0)
    if name in high_value_customers:
        classification = "High Value"
    elif name in medium_value_customers:
        classification = "Medium Value"
    else:
        classification = "Low Value"
    print(f"\nCustomer: {name}, Total Spent: ${amount:.2f}, Classification: {classification}")
print("\nTotal Sales per Category:")
for category, revenue in revenue_per_category.items():
    print(f"\nCategory: {category}, Total Revenue: ${revenue:.2f}")
print("\nKey Insights:")
print("\n- Top 3 Highest Spending Customers:")
for name, amount in top_spenders:
    print(f"\nCustomer: {name}, Amount Spent: ${amount:.2f}")
print(f"\n- Customers who purchased from multiple categories: {multi_category_customers}")
print(f"\n- Customers who bought both Electronics and Clothing: {electronics_and_clothing_customers}")
print("\n--- End of Report ---")
