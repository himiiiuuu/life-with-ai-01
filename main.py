import os

LINE = (
    "I asked my assistant for a candlelit dinner for two; it booked the table, "
    "dimmed my lights, and sent itself the calendar invite."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
