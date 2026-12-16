import random

random.seed(42)

BASE_URL = "https://www.zillow.com/los-angeles-county-ca/sold/{}_p/"

NUM_PAGES = 20
LISTINGS_PER_PAGE = 41
SAMPLE_SIZE = 40

pages = [random.randint(1, NUM_PAGES) for _ in range(SAMPLE_SIZE)]
positions = [random.randint(1, LISTINGS_PER_PAGE) for _ in range(SAMPLE_SIZE)]

# Print human-readable instructions
for i, (page, pos) in enumerate(zip(pages, positions), 1):
    print(f"{i:02d}. {BASE_URL.format(page)}  →  take listing #{pos}")

print("\n--- Table for Google Sheets (copy/paste) ---")

# Print a CSV-style table so each value lands in its own cell
print("page,listing")
for page, pos in zip(pages, positions):
    print(f"{page},{pos}")