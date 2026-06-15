
"""
python_exercise_1.py

Sort users by age while handling:
- Missing fields
- Invalid data types
- Non-dictionary records
"""

from typing import List, Dict, Any


def sort_users_by_age(users: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Sort valid users by age in ascending order.

    Args:
        users: List of user dictionaries containing:
               - name (str)
               - age (int)
               - email (str)

    Returns:
        List of validated and sorted users.
    """

    if not isinstance(users, list):
        raise TypeError("Input must be a list.")

    valid_users = []

    for user in users:

        # Skip non-dictionary entries
        if not isinstance(user, dict):
            continue

        name = user.get("name")
        age = user.get("age")
        email = user.get("email")

        # Required fields validation
        if name is None or age is None or email is None:
            continue

        # Type validation
        if not isinstance(name, str):
            continue

        if not isinstance(age, int):
            continue

        if not isinstance(email, str):
            continue

        valid_users.append(user)

    return sorted(valid_users, key=lambda u: u["age"])


if __name__ == "__main__":

    sample_users = [
        {"name": "Adam", "age": 32, "email": "adam@example.com"},
        {"name": "Sarah", "age": 25, "email": "sarah@example.com"},
        {"name": "John", "age": "40", "email": "john@example.com"},  # Invalid age
        {"name": "Mike", "email": "mike@example.com"},                # Missing age
        {"name": "Emma", "age": 28, "email": "emma@example.com"},
        "invalid_record",                                              # Invalid type
    ]

    sorted_users = sort_users_by_age(sample_users)

    for user in sorted_users:
        print(user)

