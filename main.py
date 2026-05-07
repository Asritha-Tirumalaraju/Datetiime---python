from datetime import datetime
# Get current time and date
now = datetime.now()
# Format time in a readable way
formatted_now = now.strftime("%Y-%m-%d %H:%M:%S")
print(f"Current Timestamp: {formatted_now}")
print(f"Day of the Week: {now.strftime('%A')}")
