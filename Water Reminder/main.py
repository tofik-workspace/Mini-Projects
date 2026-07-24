from plyer import notification
import time


def water_reminder():
    while True:
        notification.notify(
            title='Hydration Reminder',
            message='Time to drink water! Stay hydrated for better health.',
            timeout=10  # The notification will dismiss after 10 seconds
        )
        time.sleep(3)  # Wait for 1 hour before sending the next reminder

water_reminder()
