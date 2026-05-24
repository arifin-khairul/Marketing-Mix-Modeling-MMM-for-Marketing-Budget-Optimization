import requests

response = requests.post("http://127.0.0.1:5000/predict", json={
    "GOOGLE_PAID_SEARCH_SPEND": 50000,
    "GOOGLE_SHOPPING_SPEND": 20000,
    "GOOGLE_PMAX_SPEND": 15000,
    "META_FACEBOOK_SPEND": 30000,
    "META_INSTAGRAM_SPEND": 25000,
    "EMAIL_CLICKS": 5000,
    "ORGANIC_SEARCH_CLICKS": 8000,
    "DIRECT_CLICKS": 3000,
    "BRANDED_SEARCH_CLICKS": 2000,
    "year": 2026,
    "month": 5,
    "day_of_week": 6
})

print(response.json())