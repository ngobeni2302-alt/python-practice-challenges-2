# ==============================================================================
# QUESTION 1: group_animals(data: list) -> dict
# ==============================================================================

def group_animals(data: list) -> dict:
    """Group animals by type."""
    new_data = {}
    for i in data:
        group1 = i["name"]
        group2 = i["type"]

        if group2 not in new_data:
            new_data[group2] = []
        new_data[group2].append(group1)
    return new_data


# ==============================================================================
# QUESTION 2: check_sequence(nums: list) -> int
# ==============================================================================

def check_sequence(nums: list) -> int:
    """Find longest strictly increasing consecutive sequence."""
    if not nums:
        return 0
    
    max_length = 1
    current_length = 1
    
    for i in range(1, len(nums)):
        if nums[i] > nums[i-1]:
            current_length += 1
            max_length = max(max_length, current_length)
        else:
            current_length = 1
    
    return max_length


# ==============================================================================
# QUESTION 3: adjust_balance(amount: int, transactions: int) -> int
# ==============================================================================

def adjust_balance(amount: int, transactions: int) -> int:
    """Fix the buggy balance calculation."""
    bonus = 20
    total = (amount * transactions) + bonus

    if transactions >= 4:
        total += 15

    if total < 100:
        total = 100

    return total


# ==============================================================================
# QUESTION 4: classify_numbers(nums: list) -> list
# ==============================================================================

def classify_numbers(nums: list) -> list:
    """Classify numbers into High, Medium, Low."""
    classified_number = []

    for num in nums:
        if num < 50:
            classified_number.append("Low")
        elif num >= 50 and num <= 99:
            classified_number.append("Medium")
        else:
            classified_number.append("High")
    return classified_number

# ==============================================================================
# QUESTION 5: filter_prices(prices: list) -> list
# ==============================================================================

def filter_prices(prices: list) -> list:
    """Filter valid prices."""
    new_prices = []

    for price in prices:
        if price >= 20 and price <= 200:
            new_prices.append(price)
    return new_prices

# ==============================================================================
# QUESTION 6: scan_temperatures(temps: list) -> str
# ==============================================================================

def scan_temperatures(temps: list) -> str:
    """Stop scanning if temperature exceeds 40."""
    for temp in temps:
        if temp > 40:
            return f"Stopped at {temp}"
    return "All temperatures safe"
