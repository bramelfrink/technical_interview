# main.py
import pipeline

INPUT_FILE = "data/orders_raw.json"
OUTPUT_FILE = "data/orders_out.json"


def main():
    print("Starting pipeline...")
    result = pipeline.process_data(INPUT_FILE, OUTPUT_FILE)
    print(f"Done. Stats: {result}")


if __name__ == "__main__":
    main()
