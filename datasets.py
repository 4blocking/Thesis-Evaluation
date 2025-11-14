from faker import Faker
import pandas as pd
import json
import random
import os


fake = Faker()
output_dir = "generated_tech_industry_datasets"
os.makedirs(output_dir, exist_ok=True)

sector_index = 10
csv_indices = [sector_index + 10 * i for i in range(1, 7)]
json_indices = [sector_index + 10 * i for i in range(7, 10)]


field_pool = {
    "employment": ["work_year", "experience_level", "employment_type", "job_title", "remote_ratio", "company_size"],
    "compensation": ["salary", "salary_currency", "salary_in_usd", "bonus_usd", "stock_options_usd"],
    "location": ["employee_residence", "company_location", "country", "timezone", "city"],
    "company_info": ["company_id", "company_name", "industry", "tech_stack", "founding_year", "funding_stage", "valuation_usd"],
    "performance": ["job_satisfaction", "team_size", "projects_led", "promotion_last_year"],
    "product_data": ["release_version", "bug_count", "features_released", "platform", "deployment_status"],
    "api_metrics": ["api_calls_daily", "latency_ms", "uptime_percent", "error_rate", "auth_method"],
    "usage_data": ["monthly_active_users", "subscription_plan", "churn_rate", "data_storage_gb"]
}

def generate_schema(min_fields=8, max_fields=14):
    all_fields = []
    for cat in field_pool.values():
        all_fields.extend(random.sample(cat, k=min(len(cat), random.randint(1, 2))))
    all_fields = list(set(all_fields))

    if len(all_fields) < min_fields:
        return generate_schema(min_fields, max_fields)

    k = random.randint(min_fields, min(max_fields, len(all_fields)))
    return random.sample(all_fields, k=k)

def generate_row(schema):
    row = {}
    for field in schema:
        if field == "work_year":
            row[field] = random.randint(2015, 2025)
        elif field == "experience_level":
            row[field] = random.choice(["EN", "MI", "SE", "EX"])
        elif field == "employment_type":
            row[field] = random.choice(["FT", "PT", "CT", "FL"])
        elif field == "job_title":
            row[field] = random.choice([
                "Software Engineer", "Product Designer", "Data Analyst", "ML Ops Engineer",
                "Cloud Security Architect", "Tech Lead", "DevRel Manager"
            ])
        elif field == "remote_ratio":
            row[field] = random.choice([0, 50, 100])
        elif field == "company_size":
            row[field] = random.choice(["S", "M", "L"])
        elif field in ["salary", "salary_in_usd", "bonus_usd", "stock_options_usd", "valuation_usd"]:
            row[field] = round(random.uniform(30000, 1_000_000), 2)
        elif field == "salary_currency":
            row[field] = random.choice(["USD", "EUR", "GBP", "JPY", "INR"])
        elif field in ["employee_residence", "company_location"]:
            row[field] = fake.country_code()
        elif field == "country":
            row[field] = fake.country()
        elif field == "timezone":
            row[field] = fake.timezone()
        elif field == "city":
            row[field] = fake.city()
        elif field == "company_id":
            row[field] = f"CMP-{random.randint(1000, 9999)}"
        elif field == "company_name":
            row[field] = fake.company()
        elif field == "industry":
            row[field] = random.choice(["AI", "Blockchain", "FinTech", "Cloud", "SaaS", "E-commerce"])
        elif field == "tech_stack":
            row[field] = ", ".join(random.sample(["Python", "Go", "React", "Rust", "Node.js", "PostgreSQL"], 3))
        elif field == "founding_year":
            row[field] = random.randint(1990, 2023)
        elif field == "funding_stage":
            row[field] = random.choice(["Seed", "Series A", "Series B", "Series C", "IPO"])
        elif field == "job_satisfaction":
            row[field] = round(random.uniform(1, 5), 1)
        elif field == "team_size":
            row[field] = random.randint(1, 100)
        elif field == "projects_led":
            row[field] = random.randint(0, 15)
        elif field == "promotion_last_year":
            row[field] = random.choice(["Yes", "No"])
        elif field == "release_version":
            row[field] = f"v{random.randint(1, 5)}.{random.randint(0, 20)}.{random.randint(0, 9)}"
        elif field == "bug_count":
            row[field] = random.randint(0, 100)
        elif field == "features_released":
            row[field] = random.randint(0, 15)
        elif field == "platform":
            row[field] = random.choice(["Web", "Mobile", "Desktop", "Cloud"])
        elif field == "deployment_status":
            row[field] = random.choice(["Live", "Staging", "Beta", "Retired"])
        elif field == "api_calls_daily":
            row[field] = random.randint(100, 1_000_000)
        elif field == "latency_ms":
            row[field] = round(random.uniform(10, 1000), 2)
        elif field == "uptime_percent":
            row[field] = round(random.uniform(95.0, 100.0), 2)
        elif field == "error_rate":
            row[field] = round(random.uniform(0.0, 5.0), 2)
        elif field == "auth_method":
            row[field] = random.choice(["OAuth2", "API Key", "JWT", "Basic Auth"])
        elif field == "monthly_active_users":
            row[field] = random.randint(1000, 10_000_000)
        elif field == "subscription_plan":
            row[field] = random.choice(["Free", "Pro", "Enterprise"])
        elif field == "churn_rate":
            row[field] = round(random.uniform(0.0, 10.0), 2)
        elif field == "data_storage_gb":
            row[field] = round(random.uniform(1, 5000), 1)
        else:
            row[field] = fake.word()
    return row


print("Generating tech industry CSV datasets...")
for idx in csv_indices:
    schema = generate_schema()
    data = [generate_row(schema) for _ in range(3000)]
    df = pd.DataFrame(data)
    path = os.path.join(output_dir, f"{idx}.csv")
    df.to_csv(path, index=False)
    print(f"{path} | Fields: {schema}")

# Generate JSON
print("\nGenerating tech industry JSON datasets...")
for idx in json_indices:
    schema = generate_schema()
    data = [generate_row(schema) for _ in range(3000)]
    path = os.path.join(output_dir, f"{idx}.json")
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"{path} | Fields: {schema}")

print("\nTech industry datasets generated successfully!")
