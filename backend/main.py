from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
from babel.numbers import format_currency

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

currency_locales = {
    "USD": "en_US",
    "EUR": "de_DE",
    "RUB": "ru_RU",
    "KZT": "kk_KZ",
    "CNY": "zh_CN"
}

@app.get("/convert")
def convert(from_currency: str, to_currency: str, amount: float):

    url = "https://open.er-api.com/v6/latest/USD"
    response = requests.get(url)
    data = response.json()

    if data.get("result") != "success":
        return {"error": "Invalid base currency"}
    
    rates = data.get("rates")

    if to_currency not in rates or to_currency not in rates:
        return {"error": "Invalid currency"}

    usd_amount = amount / rates[from_currency]
    result = usd_amount * rates[to_currency]

    locale = currency_locales.get(to_currency, "en_US")

    formatted = format_currency(result, to_currency, locale=locale)

    return {
        "from": from_currency,
        "to": to_currency,
        "amount": amount,
        "rate": round(rates[to_currency], 4),
        "result": round(result, 2),
        "formatted": formatted
    }