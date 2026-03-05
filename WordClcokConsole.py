import time


def get_word_time():
    t = time.localtime()
    hour = t.tm_hour % 12
    if hour == 0: hour = 12
    minute = t.tm_min

    # Simple logic
    if minute < 5:
        return f"It is {hour} o'clock"
    elif 5 <= minute < 15:
        return f"It is ten past {hour}"
    elif 15 <= minute < 30:
        return f"It is quarter past {hour}"
    else:
        return f"It is half past {hour}"


# Run the clock
while True:
    print(get_word_time())
    time.sleep(60)  # Update every minute
