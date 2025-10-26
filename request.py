import requests

# Правильно
headers = {"Authorization": "Token 270767f15ad2a651bdde63c020417f9c46a8f92a"}
params = {"project_id": 1, "start_date": "2025-08-22", "end_date": "2025-08-28"}

response = requests.get("http://localhost:8000/report", headers=headers, params=params)
print(response.json())
