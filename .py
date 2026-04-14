# AP-Project
import time

alarms = []


def add_alarm():
    print("\n--- Add Alarm ---")
    alarm_time = input("Enter alarm time (HH:MM:SS): ")
    label = input("Enter alarm label: ")
    snooze_time = int(input("Enter snooze time in seconds: "))

    alarm = {
        "time": alarm_time,
        "label": label,
        "snooze": snooze_time
    }

    alarms.append(alarm)
    print("✅ Alarm added!\n")



def show_alarms():
    print("\n--- Your Alarms ---")
    
    if len(alarms) == 0:
        print("No alarms set.\n")
    else:
        for i in range(len(alarms)):
            alarm = alarms[i]
            print(f"{i + 1}. {alarm['time']} - {alarm['label']} (Snooze: {alarm['snooze']}s)")
        print()



def delete_alarm():
    show_alarms()
    
    if len(alarms) == 0:
        return

    try:
        num = int(input("Enter alarm number to delete: "))
        if 1 <= num <= len(alarms):
            removed = alarms.pop(num - 1)
            print(f"❌ Removed alarm: {removed['label']}\n")
        else:
            print("Invalid number\n")
    except:
        print("Invalid input\n")



def snooze_alarm(alarm):
    print("Snoozing...")
    
    future_time = time.time() + alarm["snooze"]
    new_time = time.strftime("%H:%M:%S", time.localtime(future_time))
    
    alarm["time"] = new_time
    print("New alarm time:", new_time, "\n")



def run_clock():
    print("\n⏰ Clock Started...\n")

    while True:
        current_time = time.strftime("%H:%M:%S")
        print("Current Time:", current_time)

        for alarm in alarms[:]:
            if current_time == alarm["time"]:
                print(f"\n🔔 ALARM: {alarm['label']} 🔔")

                action = input("Type 'snooze' or 'stop': ").lower()

                if action == "snooze":
                    snooze_alarm(alarm)
                else:
                    alarms.remove(alarm)
                    print("Alarm stopped and removed.\n")

        time.sleep(1)



while True:
    print("====== ALARM CLOCK MENU ======")
    print("1. Add Alarm")
    print("2. Show Alarms")
    print("3. Delete Alarm")
    print("4. Start Clock")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_alarm()

    elif choice == "2":
        show_alarms()

    elif choice == "3":
        delete_alarm()

    elif choice == "4":
        run_clock()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice\n")
