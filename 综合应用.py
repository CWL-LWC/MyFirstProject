students=[{"姓名":"小明","成绩":85},{"姓名":"小红","成绩":92},{"姓名":"小刚","成绩":78},
{"姓名":"小丽","成绩":88},{"姓名":"小王","成绩":95},{"姓名":"小张","成绩":58}]
print("===学生成绩统计系统===")
print("1所有学生信息：")
for student in students:
    print(f"{student['姓名']}:{student['成绩']}分")
print("-------------")
scores=[student["成绩"]for student in students]
average_scores =sum(scores)/len(scores )
max_score=max(scores)
min_score=min(scores)
print("===================")
print(f"全部平均分：{average_scores:.2f}分")
print(f"最高分:{max_score}分")
print(f"最低分：{min_score}分")
print("====================" )
pass_count=len([s for s in scores if s>=60])
fail_count=len([s for s in scores if s<60])
print(f"及格人数:{pass_count }")
print(f"不及格人数：{fail_count }")
print("计科15陈汶琳")
