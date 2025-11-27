
import sys

if len(sys.argv) != 3:
    script_name=sys.argv[0]
    classes_held = int(sys.argv[1])
    classes_attended = int(sys.argv[2])

else: 
    script_name=sys.argv[0]
    classes_held = 100
    classes_attended = 90

attendance_percentage = (classes_attended / classes_held) * 100

# Display result
print(f"Classes Held: {classes_held}")
print(f"Classes Attended: {classes_attended}")
print(f"Attendance Percentage: {attendance_percentage:.2f}%")
