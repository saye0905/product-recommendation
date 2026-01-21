from product_data import products

# Step 3: Print first few products
print("Sample products:", products[:3])

# Step 4: Collect customer preferences
customer_preferences = []

while True:
    pref = input("Input a preference: ")
    customer_preferences.append(pref.lower().strip())

    cont = input("Do you want to add another preference? (Y/N): ").upper()
    if cont == "N":
        break

# Step 6: Convert preferences to a set
customer_preferences = set(customer_preferences)

# Step 7: Convert product tags to sets
products_with_sets = []
for product in products:
    products_with_sets.append({
        "name": product["name"],
        "tags": set(product["tags"])
    })

# Step 8: Count matching tags
def count_matches(product_tags, preferences):
    return len(product_tags.intersection(preferences))

# Step 9: Recommendation function
def recommend_products(products, preferences):
    recommendations = []

    for product in products:
        matches = count_matches(product["tags"], preferences)
        if matches > 0:
            recommendations.append((product["name"], matches))

    # Sort by highest match count
    recommendations.sort(key=lambda x: x[1], reverse=True)
    return recommendations

# Step 10: Print results
results = recommend_products(products_with_sets, customer_preferences)

print("\nRecommended Products:")
for name, score in results:
    print(f"- {name} ({score} match(es))")



# DESIGN MEMO (write below in a comment):
# 1. What core operations did you use (e.g., intersections, loops)? Why?
# 2. How might this code change if you had 1000+ products?
