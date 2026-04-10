# โปรแกรมตัดเกรด
# input
score = int(input("ป้อนคะแนนสอบของคุณ: "))
print("คะแนนของคุณคือ: ", score)
grade = None

# process
if score >= 80 and score <= 100:
  grade = "A"
elif score >= 70 and score <= 79:
  grade = "B"
elif score >= 0 and score <= 69:
  grade = "F"
else:
  grade = "N (Invalid)"

# output
print("เกรดของคุณคือ: ", grade)