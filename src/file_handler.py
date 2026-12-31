from pathlib import Path
import csv

def workspace_validator() -> None:
    root = Path(__file__).resolve().parent.parent
    workspace_layout = [
            "data",
            "data/input",
            "output",
            "output/cleaned",
            "output/rejected",
            "logs"
            ]
    not_found: list[str] = []
    
    for folder in workspace_layout:
        folder_check = root / folder
        if folder_check.is_dir():
            continue
        not_found.append(folder)

    if not_found:
        create_workspace(not_found, root)

def create_workspace(not_found: list[str], root: Path) -> None:

    try:
        for folder in not_found:
            folder_create = root / folder
            folder_create.mkdir(parents=True, exist_ok=True)
        print("Missing workspace directories created")
        return

    except FileExistsError:
        print("A file conflicts with a required directory")
        raise

    except PermissionError:
        print("Insufficient permissions to create workspace")
        raise


def find_raw_data() -> None:

    file_path = Path(__file__).resolve().parent.parent / "data" / "input"
    csv_raw = list(file_path.rglob("*.csv"))

    return csv_raw

def open_raw_files() -> list[dict[str, str | list[str] | list[dict[str, str]]]]:

    csv_raw = []
    file_path = Path(__file__).resolve().parent.parent / "data" / "input"
    raw_data = list(file_path.rglob("*.csv"))

    for file in raw_data:
        file_dict = {}
        with open(file, 'r') as f:
            records = csv.DictReader(f)
            file_dict["name"] = file.name
            file_dict["records"] = list(records)
            file_dict["headers"] = records.fieldnames or []
            csv_raw.append(file_dict)
    
    return csv_raw

if __name__ == "__main__": 
    print(open_raw_files())
