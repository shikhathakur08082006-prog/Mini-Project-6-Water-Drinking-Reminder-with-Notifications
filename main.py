import time
from plyer import notification

def water_reminder():
   

    while True:
    
        notification.notify(
            title="Water Reminder for Shikha",
            message="Time to sip water and stay hydrated.",
            timeout=10
        )
        time.sleep(3600) # remind every hour
        time.sleep(5) #for teste\ing purpose,remind every 3 seconds

water_reminder()