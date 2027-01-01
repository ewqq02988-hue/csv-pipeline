import datetime as dt

def clean_rows(file):
    
    for row in file:

        row["order_id"] = clean_order_id(row["order_id"])
        row["order_date"] = clean_order_date(row["order_date"])
        row["customer_id"] = clean_customer_id(row["customer_id"])
        row["country"] = clean_country(row["country"])
        row["currency"] = clean_currency(row["currency"])
        row["product_category"] = clean_product_category(row["product_category"])
        row["items"] = clean_items(row["items"])
        row["order_total"] = clean_order_total(row["order_total"])
        row["delivery_days"] = clean_delivery_days(row["delivery_days"])
        row["returned"] = clean_returned(row["returned"])
        row["rating"] = clean_rating(row["rating"])

    return file


def clean_order_id(order_id: str) -> str:
    return order_id.strip().upper()

def clean_order_date(order_date: str) -> str:

    date_formats = [
            "%m/%d/%Y",
            "%Y-%m-%d",
            "%d.%m.%y"
            ]
    for date_format in date_formats:
        try:
            parsed_date = dt.datetime.strptime(order_date.strip(), date_format)
            return parsed_date.strftime("%m/%d/%Y")
        except ValueError:
            continue

def clean_customer_id(customer_id: str) -> str:
    return customer_id.strip().upper()

def clean_country(country: str) -> str:

    countries = {
            "United States": ["unitedstates", "usa", "us"],
            "Germany": ["germany", "deutschland", "de", "deu"],
            "France": ["france", "fr", "fra"],
            "Canada": ["canada", "ca", "can"],
            "United Kingdom": ["unitedkingdom", "england", "gb", "gbr", "uk"],
            "Ghana": ["ghana", "gh", "gha"],
            "Nigeria": ["nigeria", "ng", "nga"]
            }

    country = country.replace(" ", "")
    country = country.replace(".", "")

    for country_name, alias in countries.items():
        if country.lower() in alias:
            return country_name

def clean_currency(currency: str) -> str:
    currency = currency.replace('.', '')
    return currency.strip().upper()
    
def clean_product_category(product_category: str) -> str:
    
    categories = {
            "beauty": "Beauty",
            "books": "Books",
            "clothing": "Clothing",
            "electronics": "Electronics",
            "home & kitchen": "Home & Kitchen",
            "sports": "Sports",
            "toys": "Toys"
            }
    
    return categories[product_category.strip().lower()]

def clean_items(items: str) -> str:
    return items.strip()

def clean_order_total(order_total: str) -> str:
    return order_total.strip()

def clean_delivery_days(delivery_days: str) -> str:
    return delivery_days.strip()

def clean_returned(returned: str) -> str:
    
    standard_returned = {
            "yes": "Yes",
            "y": "Yes",
            "no": "No",
            "n": "No"
            }

    return standard_returned[returned.strip().lower()]

def clean_rating(rating: str) -> str:
    if rating.strip() == '':
        return ''
    else:
        return rating.strip()

if __name__ == "__main__":
    file = [
            {
        "order_id": "sn123456",
        "order_date": "12.05.13",
        "customer_id": "c1234  ",
        "country": "  US A",
        "currency": "usd",
        "product_category": " home & kitchen",
        "items": "1",
        "order_total": "12.12",
        "delivery_days": "3",
        "returned": "no",
        "rating": ""
        }
            ]
    print(clean_rows(file))
