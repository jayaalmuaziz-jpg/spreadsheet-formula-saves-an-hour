"""Write entry.txt: one spreadsheet formula that saves an hour."""

ENTRY = """THE OVERDUE LIST THAT BUILDS ITSELF

One formula, Google Sheets or Excel 365. Columns: A=Client, B=Due date, C=Status.

=FILTER(A2:C100,(C2:C100="Unpaid")*(B2:B100<TODAY()),"Nothing overdue")

It spills a live chase-list of every unpaid, past-due row. No sorting, no copy-paste, no stale Monday export: it rebuilds itself every day, so the hour you spent filtering and chasing becomes a glance.

Example
Ana | 10 Dec | Unpaid
Ben | 20 Dec | Unpaid
Cy  | 01 Dec | Paid
Result (on 15 Dec): only Ana's row. Ben is not due yet; Cy already paid.

Checklist
[ ] Due dates are real dates, not text (Format > Number > Date)
[ ] Status is spelled exactly "Unpaid" (use data validation)
[ ] Leave empty rows below so the result can spill
[ ] Sort the source by due date: oldest, angriest first
[ ] Widen the range (A2:C1000) before you outgrow it
"""


def main() -> None:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
