# python-practice-challenges-2

This is the second set of Python practice problems focused on:
- Logical thinking
- Debugging
- Data grouping
- Sequence analysis

Implement all functions in `questions_set2.py` so that all unit tests pass.

---

## 📌 QUESTIONS OVERVIEW

### 1. group_animals(data: list) -> dict

**Goal:**  
Group animals by their type.

**Input:**
```python
[
  {"name": "Lion", "type": "Mammal"},
  {"name": "Eagle", "type": "Bird"}
]

Output:

{
  "Mammal": ["Lion"],
  "Bird": ["Eagle"]
}
2. check_sequence(nums: list) -> int

Goal:
Find the length of the longest strictly increasing consecutive sequence.

Example:

[1, 2, 3, 1, 2, 3, 4] → 4
[9, 8, 7] → 1
3. adjust_balance(amount: int, transactions: int) -> int

Goal:
Fix the buggy function.

Rules:

Bonus = 20
Total = (amount × transactions) + bonus
If transactions ≥ 4 → add 15
Minimum result = 100
4. classify_numbers(nums: list) -> list

Goal:
Convert numbers into categories:

"High" → ≥ 100
"Medium" → 50–99
"Low" → < 50

Example:

[120, 75, 30] → ["High", "Medium", "Low"]
5. filter_prices(prices: list) -> list

Goal:
Filter prices between 20 and 200 (inclusive)

Rules:

Ignore values below 0 or above 500

Example:

[10, 20, 150, 600, -5] → [20, 150]
6. scan_temperatures(temps: list) -> str

Goal:
Stop processing if temperature exceeds 40

Return:

"Stopped at X"
"All temperatures safe"

Example:

[30, 35, 45] → "Stopped at 45"
[20, 25, 30] → "All temperatures safe"
▶️ HOW TO RUN TESTS
✅ Run ALL tests
python test_set2.py
✅ Run specific test class
python -m unittest test_set2.TestSetTwo
✅ Run a single test
python -m unittest test_set2.TestSetTwo.test_group_animals
