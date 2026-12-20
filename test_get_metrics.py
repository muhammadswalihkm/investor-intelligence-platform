from database.metrics import get_metrics

metrics = get_metrics("apple", 2024)

if metrics:
    for key, value in metrics.items():
        print(f"{key}: {value}")
else:
    print("No financial metrics found.")