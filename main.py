"""The 3 A.M. Refactor Commit Message, in One Line."""

LINE = (
    "refactor: taught the office fridge to approve expense reports; "
    "it has reimbursed itself $312 for milk and promoted the yogurt"
)


def main() -> None:
    assert len(LINE) <= 160, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
