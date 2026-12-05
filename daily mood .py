import datetime

user_name = input("Enter your name: ")
feeling = input("Mood (happy/sad/tired/stressed/excited): ")
battery = int(input("Energy (1-10): "))

if battery < 3:
    print("Low energy — rest up.")

if battery >= 5:
    print("Good energy — stay productive!")
else:
    print("Take it easy and relax.")

if feeling == "happy":
    tip = "Keep sharing your cheerful vibes!"
elif feeling == "sad":
    tip = "Reach out to a friend or do something uplifting."
elif feeling == "tired":
    tip = "Drink water, pause, and rest your mind."
elif feeling == "stressed":
    tip = "Try slow breathing or a quick task list."
elif feeling == "excited":
    tip = "Channel that energy into a creative idea!"
else:
    tip = "Every emotion is valid. Take care."

now_time = datetime.datetime.now()

print("\n--- MOOD REPORT ---")
print("Name:", user_name)
print("Mood:", feeling)
print("Energy:", battery)
print("Time:", now_time)
print("Tip:", tip)
