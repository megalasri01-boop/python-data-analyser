import statistics

def analyze_data(numbers):
    print("--- Basic Data Analysis Report ---")
    print(f"Total Count: {len(numbers)}")
    print(f"Highest Value: {max(numbers)}")
    print(f"Lowest Value: {min(numbers)}")
    print(f"Average (Mean): {statistics.mean(numbers):.2f}")
    print(f"Median Value: {statistics.median(numbers)}")

if __name__ == "__main__":
    sample_sales = [1200, 1550, 980, 2100, 1750, 1400, 1900]
    analyze_data(sample_sales)
