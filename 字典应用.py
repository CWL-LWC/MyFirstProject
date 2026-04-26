students={'01':'张三','02':'李四'}
student_id=input("请输入学号：")
if student_id in students:
    print(f"学号{student_id },对应的姓名是{students[student_id ] }")
else:
    name=input(f"学号{student_id }不存在，请输入对应姓名：")3
    students [student_id ]=name
    print(f"已添加新学生信息{student_id },姓名{name}")
    print(f"更新后的学生名单为{students }")
    print("25计科15陈汶琳")
