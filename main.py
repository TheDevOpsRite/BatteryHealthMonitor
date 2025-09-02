import psutil 
import time 
import winsound
import threading 
import tkinter as tk 
import sys

# Settings 
CHECK_INTERVAL = 30  # seconds
MAX_SAFE_CHARGE = 80  # percent
ALERT_SOUND_FREQ = 1000  # Hz
ALERT_SOUND_DURATION = 1000  # milliseconds

stop_flag = False # global flag to stop monitoring 

def beep():
    winsound.Beep(ALERT_SOUND_FREQ, ALERT_SOUND_DURATION)
 
def monitor_Battery():
    global stop_flag
    print("Battery Monitor started..")
    print("Press Ctrl+C to force stop the script")
    while True:
        battery = psutil.sensors_battery()
        percent = battery.percent
        charging = battery.power_plugged
        
        if not charging:
            print("Charger Unplugged. Monitoring paused")
            break
        print(f"Battery at {percent}% and charging {charging}") 
        if percent >= MAX_SAFE_CHARGE:
            print("Battery charged to safe limit. Please unplug the charger to keep it safe.")
            beep()
        elif percent < MAX_SAFE_CHARGE:
            print("Battery is charging...")       
            time.sleep(CHECK_INTERVAL)
            
        for _ in range(CHECK_INTERVAL):
            if stop_flag:
                break
            time.sleep(1)
    print("Battery Monitoring Stopped..")   

def stop_monitor():
    global stop_flag
    stop_flag = True
    root.destroy()
    sys.exit(0)             
 
# GUI SETUP
root = tk.Tk()
root.title("Battery Monitor")
root.geometry("200x100")
root.resizable(False, False)

label = tk.Label(root, text="Battery Monitor is running...", font=("Arial", 12))
label.pack(pady=5)

stop_btn = tk.Button(root, text="Stop Monitoring", command=stop_monitor, bg="red", fg="white", font=("Arial", 12))
stop_btn.pack(pady=5)

# runn monitor in background thread
threading.Thread(target=monitor_Battery, daemon=True).start()
root.mainloop()

