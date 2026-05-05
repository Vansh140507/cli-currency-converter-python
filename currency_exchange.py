exchange_rates = {
    # Americas
    "USD": 1.0,             # US Dollar (base)
    "ARS": 1402.07,         # Argentine Peso
    "BRL": 4.9643,          # Brazilian Real
    "CAD": 1.3616,          # Canadian Dollar
    "CLP": 912.19,          # Chilean Peso
    "COP": 3728.81,         # Colombian Peso
    "MXN": 17.4842,         # Mexican peso

    # Europe
    "EUR": 0.8556,          # Euro
    "GBP": 0.7385,          # British Pound
    "CHF": 0.7836,          # Swiss Franc
    "CZK": 20.8668,         # Czech Koruna
    "DKK": 6.3934,          # Danish Krone
    "HUF": 311.04,          # Hungarian Forint
    "ISK": 122.68,          # Icelandic Krona
    "NOK": 9.2676,          # Norwegian Krone
    "PLN": 3.6385,          # Polish Zloty
    "RON": 4.4648,          # Romanian Leu
    "RUB": 75.409,          # Russian Ruble
    "SEK": 9.2805,          # Swedish Krona

    # Asia-Pacific
    "AUD": 1.3964,          # Australian Dollar
    "BND": 1.2769,          # Bruneian Dollar
    "CNY": 6.8295,          # Chinese Yuan
    "HKD": 7.8361,          # Hong Kong Dollar
    "IDR": 17424.72,        # Indonesian Rupiah
    "INR": 95.3466,         # Indian Rupee
    "IRR": 1315534.61,      # Iranian Rial
    "JPY": 157.585,         # Japanese Yen
    "KRW": 1474.25,         # South Korean Won
    "KZT": 464.61,          # Kazakhstani Tenge
    "LKR": 319.70,          # Sri Lankan Rupee
    "MYR": 3.9618,          # Malaysian Ringgit
    "NPR": 152.63,          # Nepalese Rupee
    "NZD": 1.7001,          # New Zealand Dollar
    "PHP": 61.5522,         # Philippine Peso
    "PKR": 278.79,          # Pakistani Rupee
    "SGD": 1.2769,          # Singapore Dollar
    "THB": 32.7337,         # Thai Baht
    "TWD": 31.613,          # Taiwan New Dollar

    # Middle East & Africa
    "AED": 3.673,           # UAE Dirham
    "BHD": 0.376,           # Bahraini Dinar
    "BWP": 13.5552,         # Botswana Pula
    "ILS": 2.9474,          # Israeli Shekel
    "KWD": 0.3081,          # Kuwaiti Dinar
    "LYD": 6.34,            # Libyan Dinar
    "MUR": 46.9505,         # Mauritian Rupee
    "OMR": 0.3849,          # Omani Rial
    "QAR": 3.64,            # Qatari Riyal
    "SAR": 3.75,            # Saudi Riyal
    "ZAR": 16.7673,         # South African Rand
}

amount=int(input("enter amount\n"))
from_currency=input("from currency\n").upper()
to_currency=input("to currency\n").upper()
if to_currency not in exchange_rates:
    print("invalid currency")
elif from_currency not in exchange_rates:
    print("invalid currency")
else:
    amount_in_usd= amount / exchange_rates[from_currency]
    result= amount_in_usd * exchange_rates[to_currency]
    print(round(result,4))
                                           


    