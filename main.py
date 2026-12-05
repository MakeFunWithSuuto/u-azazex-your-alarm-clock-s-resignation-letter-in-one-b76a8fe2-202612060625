import os

LINE = "Dear Owner, after 1,142 mornings of \"five more minutes,\" I resign, effective in five minutes. Handover note: you are already late. The sun has your number."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
