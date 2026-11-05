
from functools import wraps
from typing import Callable, Any

# Each record contains a student ID and an activity name.
Record = tuple[str, str]


def track_calls(func: Callable) -> Callable:
    """Count how many times a decorated function is called."""
    wrapper.call_count = 0
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    return wrapper


@track_calls
def analyze_records(records: list[Record]) -> dict[str, Any]:
    """
    Return student counts, activity counts, and most active student.

    If student counts tie, choose the lexicographically smallest ID.
    """

    student_counts: dict[str, int] = {}
    activity_counts: dict[str, int] = {}

    def count_records(index: int) -> None:
        # Base case: all records have been processed.
        if index == len(records):
            return

        # Get the current record.
        student_id, activity = records[index]

        # Count this student's records.
        student_counts[student_id] = (
            student_counts.get(student_id, 0) + 1
        )

        # Count this activity.
        activity_counts[activity] = (
            activity_counts.get(activity, 0) + 1
        )

        # Recursively process the next record.
        count_records(index + 1)

    count_records(0)

    # Find the most active student.
    most_active_student = None

    if student_counts:
        most_active_student = min(
            student_counts,
            key=lambda student_id: (
                -student_counts[student_id],
                student_id,
            ),
        )

    return {
        "student_counts": student_counts,
        "activity_counts": activity_counts,
        "most_active_student": most_active_student,
    }


def count_student_records(
    records: list[tuple[str, str]],
    student_id: str,
    index: int = 0,
) -> int:
    """Recursively count records for a student without modifying the list."""

    # Base case: no records remain.
    if index == len(records):
        return 0

    # Count the current record if its student ID matches.
    current_count = 1 if records[index][0] == student_id else 0

    # Add the current result to the count of the remaining records.
    return current_count + count_student_records(
        records, student_id, index + 1
    )


# Sample data
records: list[Record] = [
    ("ST01", "Python"),
    ("ST02", "HTML"),
    ("ST01", "Python"),
    ("ST03", "CSS"),
    ("ST02", "HTML"),
    ("ST01", "JavaScript"),
    ("ST03", "CSS"),
    ("ST01", "Python"),
]


def run_tests() -> None:
    """Run tests for analysis, recursion, and the decorator."""
    # Test 1: Empty input
    result = analyze_records([])
    assert result == {
        "student_counts": {},
        "activity_counts": {},
        "most_active_student": None,
    }

    # Test 2: One record
    result = analyze_records([("ST01", "Python")])
    assert result["student_counts"] == {"ST01": 1}
    assert result["activity_counts"] == {"Python": 1}
    assert result["most_active_student"] == "ST01"

    # Test 3: Repeated student and activity
    result = analyze_records([
        ("ST01", "Python"),
        ("ST01", "Python"),
        ("ST01", "HTML"),
    ])
    assert result["student_counts"] == {"ST01": 3}
    assert result["activity_counts"] == {"Python": 2, "HTML": 1}

    # Test 4: Unknown student ID
    assert count_student_records(records, "ST99") == 0

    # Test 5: Tied counts choose the smallest ID
    result = analyze_records([
        ("ST02", "Python"),
        ("ST01", "HTML"),
    ])
    assert result["most_active_student"] == "ST01"

    # Test 6: Sample data
    result = analyze_records(records)
    assert result["student_counts"] == {
        "ST01": 4,
        "ST02": 2,
        "ST03": 2,
    }
    assert result["activity_counts"] == {
        "Python": 3,
        "HTML": 2,
        "CSS": 2,
        "JavaScript": 1,
    }
    assert result["most_active_student"] == "ST01"

    # Test 7: Recursive count for a known student
    assert count_student_records(records, "ST01") == 4
    assert count_student_records(records, "ST02") == 2

    # Test 8: Empty recursive input
    assert count_student_records([], "ST01") == 0

    # Test 9: The input list is not modified
    original = records.copy()
    count_student_records(records, "ST01")
    assert records == original

    # Test 10: Decorator count increases on each call
    before = analyze_records.call_count
    analyze_records([])
    analyze_records([])
    analyze_records([])
    assert analyze_records.call_count == before + 3

    print("All 10 tests passed!")


if __name__ == "__main__":
    run_tests()

    result = analyze_records(records)
    print("\nAnalysis:")
    print(result)

    print("\nRecursive count for ST01:")
    print(count_student_records(records, "ST01"))

    print("\nTotal analyzer calls:")
    print(analyze_records.call_count)
