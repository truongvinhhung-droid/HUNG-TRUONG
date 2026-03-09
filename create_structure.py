from pathlib import Path

def create_stock_agent_structure():
    # Đường dẫn gốc
    base_path = Path("stock_agent")
    
    # Tạo các thư mục
    directories = [
        base_path / "data",
        base_path / "reports", 
        base_path / "src"
    ]
    
    for dir_path in directories:
        dir_path.mkdir(parents=True, exist_ok=True)
    
    # Tạo các file Python trong src/
    src_files = [
        "fetch_data.py",
        "indicators.py", 
        "scoring.py",
        "report.py",
        "main.py"
    ]
    
    for filename in src_files:
        (base_path / "src" / filename).touch()
    
    # Tạo file symbols.csv và requirements.txt ở thư mục gốc
    root_files = ["symbols.csv", "requirements.txt"]
    for filename in root_files:
        (base_path / filename).touch()

if __name__ == "__main__":
    create_stock_agent_structure()
    print("✅ Đã tạo xong cấu trúc thư mục stock_agent/")
    print("""
Cấu trúc đã tạo:
stock_agent/
├── data/
├── reports/
├── src/
│   ├── fetch_data.py
│   ├── indicators.py
│   ├── scoring.py
│   ├── report.py
│   └── main.py
├── symbols.csv
└── requirements.txt
    """)
