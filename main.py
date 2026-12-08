import os

LINE = "Text one person you trust, 'I'm starting over — can we have coffee this week?' and let someone walk in with you."

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8', newline='') as f:
    f.write(LINE)
