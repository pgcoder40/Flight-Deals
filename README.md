# ✈️ Flight Deals Tracker

A Python automation project that searches for cheap flights from **Chennai (MAA)** to popular international destinations and sends **WhatsApp + Email alerts** when a low price is found.

---

## 📌 Features

- 🔍 Searches direct and indirect flights from Chennai (MAA)
- 💰 Compares prices in **INR** against your target price
- 📲 Sends **WhatsApp alerts** via Twilio when a deal is found
- 📧 Sends **Email alerts** to all registered customers
- 🔗 Includes a **Google Flights booking link** in every alert
- 🗓️ Searches flights departing **1 week from today**, returning **2 weeks from today**
- 📊 Manages destination data and customer emails via **Google Sheets (Sheety API)**
- ⚡ Caches API responses to preserve your free plan quota

---

## 🏗️ Project Structure

```
Flight-deals/
│
├── main.py                  # Main script — orchestrates the entire flow
├── flight_search.py         # Searches flights using SerpAPI Google Flights
├── flight_data.py           # Parses flight data and finds cheapest option
├── data_manager.py          # Reads/writes destination & customer data via Sheety
├── notification_manager.py  # Sends WhatsApp and Email notifications
├── .env                     # Environment variables (never push this to GitHub)
├── .gitignore               # Excludes .env and cache files
└── README.md                # Project documentation
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.13 | Core language |
| SerpAPI | Google Flights search |
| Sheety | Google Sheets as a database |
| Twilio | WhatsApp notifications |
| SMTP / Gmail | Email notifications |
| requests-cache | Caching API responses |
| python-dotenv | Managing environment variables |

---

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/your-username/flight-deals.git
cd flight-deals
```

### 2. Install dependencies
```bash
pip install requests requests-cache twilio python-dotenv
```

### 3. Create a `.env` file
Create a `.env` file in the root directory and add the following:

```env
# Sheety API
SHEETY_PRICES_ENDPOINT=your_sheety_prices_endpoint
SHEETY_USERS_ENDPOINT=your_sheety_users_endpoint
SHEETY_USERNAME=your_sheety_username
SHEETY_PASSWORD=your_sheety_password

# SerpAPI
SERPAPI_API_KEY=your_serpapi_key

# Email
EMAIL_PROVIDER_SMTP_ADDRESS=smtp.gmail.com
MY_EMAIL=your_email@gmail.com
MY_EMAIL_PASSWORD=your_app_password

# Twilio
TWILIO_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_VIRTUAL_NUMBER=your_twilio_number
TWILIO_VERIFIED_NUMBER=your_verified_number
TWILIO_WHATSAPP_NUMBER=your_twilio_whatsapp_number
```

> ⚠️ **Never push your `.env` file to GitHub!**

### 4. Set up Google Sheets via Sheety
Create a Google Sheet with two tabs:

**Tab 1 — `prices`**
| city | iataCode | lowestPrice |
|------|----------|-------------|
| Paris | CDG | 85000 |
| Frankfurt | FRA | 80000 |
| Tokyo | NRT | 105000 |
| Dubai | DXB | 45000 |
| Singapore | SIN | 58000 |
| London | LHR | 98000 |
| Bangkok | BKK | 38000 |
| Kuala Lumpur | KUL | 46000 |
| New York | JFK | 145000 |
| Sydney | SYD | 108000 |
| Amsterdam | AMS | 105000 |
| Toronto | YYZ | 170000 |

**Tab 2 — `users`**
| timestamp | whatIsYourFirstName? | whatIsYourLastName | whatIsYourEmail? |
|-----------|---------------------|-------------------|-----------------|
| (auto) | Gokul | P | your@email.com |

### 5. Run the project
```bash
python main.py
```

---

## 📲 How It Works

1. Fetches destination list and customer emails from Google Sheets
2. For each destination, searches **direct flights** from MAA departing in 1 week
3. If no direct flight found, searches for **indirect flights**
4. If the found price is **lower than your target price**, it:
   - Sends a **WhatsApp message** with flight details
   - Sends an **Email** to all registered customers
   - Includes a **Google Flights booking link** to book instantly

---

## 📩 Sample Alert

```
Low price alert! Only INR 33807 to fly direct with IndiGo
from MAA to BKK, with 0 stop(s).
Depart: 2026-06-27 | Return: 2026-07-04.
Book here: https://www.google.com/travel/flights?q=Flights+from+MAA+to+BKK+on+2026-06-27+returning+2026-07-04
```

---

## 🔐 .gitignore

Make sure your `.gitignore` includes:
```
.env
flight_cache.sqlite
__pycache__/
*.pyc
```

---

