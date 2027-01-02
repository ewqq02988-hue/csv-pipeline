from pathlib import Path
import csv

def output_writer(file, rejected):
    
    clean_output_writer(file)

    rejected_output_writer(rejected)

    print("all done")

def clean_output_writer(file):
    
    root = Path(__file__).resolve().parent.parent
    file_name = f"{file['name']}_cleaned.csv"
    output_path = root / "output" / "cleaned" / file_name

    with open(output_path , 'w', newline='') as csvfile:

        writer = csv.DictWriter(csvfile, fieldnames=file["headers"])
        writer.writeheader()

        for row in file["records"]:
            writer.writerow(row)

def rejected_output_writer(file):

    root = Path(__file__).resolve().parent.parent
    file_name = f"{file['name']}_rejected.csv"
    output_path = root / "output" / "rejected" / file_name

    with open(output_path , 'w', newline='') as csvfile:

        writer = csv.DictWriter(csvfile, fieldnames=file["headers"])
        writer.writeheader()

        for row in file["records"]:
            writer.writerow(row)

def report_writer():
    pass

if __name__ == "__main__":
    file = {
            "name": "hello",
            "records": [
            {
                "order_id": "SN123456",
                "order_date": "12.05.13",
                "customer_id": "C1234",
                "country": "USA",
                "currency": "USD",
                "product_category": "Home & Kitchen",
                "items": "1",
                "order_total": "12.12",
                "delivery_days": "3",
                "returned": "No",
                "rating": ''
                }
            ],
            "headers": [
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
                ]
            }
    clean_output_writer(file)
    rejected_output_writer(file)
