from decimal import Decimal
import datetime as dt
import re

def validate_files(files):
    
    invalid_files = []
    valid_files = []

    for file in files:
        if not file["records"] or not file["header"]:
            invalid_files.append(file)
            continue

        valid_files.append(file)

    return valid_files, invalid_files
        

def validate_headers(headers: list[str]) -> dict[str, str] | None:

    valid_headers: = {
            "order_id",
            "order_date",
            "customer_id",
            "country",
            "currency",
            "product_category",
            "items",
            "order_total",
            "delivery_days",
            "returned",
            "rating"
            }
    
    invalid_headers: list[str] = find_invalid_headers(headers, valid_headers)
    missing_headers: list[str] = find_missing_headers(headers, valid_headers)
    duplicate_headers: list[str] = find_duplicate_headers(headers, valid_headers)

    header_errors: dict[str,list[str] | None] = {}

    if invalid_headers:
        header_errors["invalid"] = invalid_headers
    if missing_headers:
        header_errors["missing"] = missing_headers
    if duplicate_headers:
        header_errors["duplicate"] = duplicate_headers

    return header_errors

def find_invalid_headers(headers: list[str],
                         valid_headers: set[str]
                         ) -> list[str]:
        return header for header in headers if header not in valid_headers

def find_missing_headers(headers: list[str],
                         valid_headers: set[str]
                         ) -> list[str]:
        return header for header in valid_headers if header not in headers

def find_duplicate_headers(headers: list[str]) -> list[str]:
    duplicate_headers: list[str] = []
    seen = set()
    for header in headers:
        if header not in seen:
            seen.add(header)
            continue
        duplicate_headers.append(header)
    return duplicate_headers

def validate_rows(file: 
                  list[dict[str, str]]
                  ) -> tuple[list[dict[str, str]], list[dict[str,str]]]:

    valid_row: list[dict[str, str]] = []
    invalid_rows: list[dict[str, str]] = []
    
    file, duplicated_rows = check_duplicate(file)

    for row in file:
        if not validate_order_id(row["order_id"]):
            if check_blank(row["order_id"]):
                print("Value is blank")
            invalid_rows.append(row)
            continue

        if not validate_order_date(row["order_date"]):
            if check_blank(row["order_date"]):
                print("Value is blank")
            invalid_rows.append(row)

            continue
        if not validate_customer_id(row["customer_id"]):
            if check_blank(row["customer_id"]):
                print("Value is blank")
            invalid_rows.append(row)
            continue
        
        if not validate_country(row["country"]):
            if check_blank(row["country"]):
                print("Value is blank")
            invalid_rows.append(row)
            continue

        if not validate_currency(row["currency"]):
            if check_blank(row["currency"]):
                print("Value is blank")
            invalid_rows.append(row)
            continue

        if not validate_product_category(row["product_category"]):
            if check_blank(row["product_category"]):
                print("Value is blank")
            invalid_rows.append(row)
            continue

        if not validate_items(row["items"]):
            if check_blank(row["items"]):
                print("Value is blank")
            invalid_rows.append(row)
            continue

        if not validate_order_total(row["order_total"]):
            if check_blank(row["order_total"]):
                print("Value is blank")
            invalid_rows.append(row)
            continue

        if not validate_delivery_days(row["delivery_days"]):
            if check_blank(row["delivery_days"]):
                print("Value is blank")
            invalid_rows.append(row)
            continue

        if not validate_returned(row["returned"]):
            if check_blank(row["returned"]):
                print("Value is blank")
            invalid_rows.append(row)
            continue

        if not validate_rating(row["rating"]):
            invalid_rows.append(row)
            continue

        valid_rows.append(row)

    return valid_rows, invalid_rows

def validate_order_id(order_id: str) -> bool:
    return bool(re.fullmatch(r"SN\d{6}", order_id.strip(), re.IGNORECASE))

def validate_order_date(order_date: str) -> bool:

    date_formats = [
            "%m/%d/%Y",
            "%Y-%m-%d",
            "%d.%m.%y"
            ]

    for date_format in date_formats:
        try:
            dt.datetime.strptime(order_date.strip(), date_format)
            return True
        except ValueError:
            continue

    return False

def validate_customer_id(customer_id: str) -> bool:
    return bool(re.fullmatch(r"C\d{4}", customer_id.strip(), re.IGNORECASE))

def validate_country(country: str) -> bool:
    countries = [
            "unitedstates",
            "us",
            "usa",
            "germany",
            "deutschland",
            "de",
            "deu",
            "france",
            "fr",
            "fra",
            "canada",
            "ca",
            "can",
            "unitedkingdom",
            "england",
            "gb",
            "gbr",
            "uk",
            "ghana",
            "gh",
            "gha",
            "nigeria",
            "ng",
            "nga"
            ]
    country = country.replace('.', '')
    country = country.replace('-', '')
    country = country.replace(' ', '')
    return country.strip().lower() in countries


def validate_currency(currency: str) -> bool:
    currencies = [
            "usd",
            "gbp",
            "cad",
            "eur",
            "ghs",
            "ngn"
            ]
    currency = currency.replace('.', '')
    currency = currency.replace('-', '')
    currency = currency.replace(' ', '')
    return currency.strip().lower() in currencies
            
    

def validate_product_category(product_category: str) -> bool:
    categories = [
            "beauty",
            "books",
            "clothing",
            "electronics",
            "home & kitchen",
            "sports",
            "toys",
            ]
    return product_category.strip().lower() in categories

def validate_items(items: str) -> bool:
    try:
        return int(items.strip()) > 0
    except:
        return False

def validate_order_total(order_total: str) -> bool:
    try:
        return Decimal(order_total.strip()) > 0
    except:
        return False

def validate_delivery_days(delivery_days: str) -> bool:
    try:
        return int(delivery_days.strip()) > 0
    except:
        return False

def validate_returned(returned: str) -> bool:
    valid_returned = [ "yes", "no", 'y', 'n'] 
    return returned.strip().lower() in valid_returned

def validate_rating(rating: str) -> bool:
    try:
        rating = int(rating.strip())
    except:
        return False
    
    return rating >= 1 and rating <= 5

def check_blank(value: str) -> bool:
    return value.strip() == ''

def check_duplicate(file):

    duplicate_rows = set()
    seen = set()

    for row in file:
        if row["order_id"] in seen:
            duplicate_rows.add(row)
        else:
            seen.add(row["order_id"])

    invalid_rows = []
    valid_rows = []

    for row in file:
        if row["order_id"] in duplicated_rows:
            invalid_rows.append(row)
        else:
            valid_rows.append(row)

    return valid_rows, invalid_rows
        
if __name__ == "__main__":
    file = [
        {
    "order_id": "SN123456",
    "order_date": "12.05.13",
    "customer_id": "C1234",
    "country": "USA",
    "currency": "USD",
    "product_category": "home & kitchen",
    "items": "1",
    "order_total": "23.23",
    "delivery_days": "3",
    "returned": "No",
    "rating": "3"
    },
    ]
    print(validate_rows(file))
    headers = [
            "order_id",
            "order_date",
            "customer_id",
            "country",
            "currency",
            "product_category",
            "items",
            "order_total",
            "delivery_days",
            "returned",
            "rating",
            "rating"
            ]
    print(validate_headers(headers))
