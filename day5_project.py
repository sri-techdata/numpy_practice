import numpy as np
import time
students = np.array(["A", "B", "C", "D", "E"])
attendance = np.zeros(5)
for hour in range(1, 4): 
    print(f"\n--- Hour {hour} ---")
    new_attendance = np.random.randint(0, 2, 5)
    attendance += new_attendance
    print("Current Attendance Count:", attendance)
    percentage = (attendance / hour) * 100
    print("Attendance %:", percentage)
    eligible = students[percentage >= 75]
    low = students[percentage < 75]
    print("Eligible:", eligible)
    print("Low Attendance:", low)
    time.sleep(1) 
    print("\n" + "="*40)
print("FINAL SESSION SUMMARY")
print("="*40)
for i in range(len(students)):
    status = "PASS" if percentage[i] >= 75 else "FAIL"
    print(f"{students[i]:<8} | {percentage[i]:>5.1f}% | Exam Status: {status}") 