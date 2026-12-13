from datetime import datetime

now = datetime.now()
for label, value in (("Hours", now.hour), ("Minutes", now.minute), ("Seconds", now.second)):
    print(f"{label:8} {value:02} = {value:06b}")
