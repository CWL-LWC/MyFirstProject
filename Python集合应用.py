club_one={'张三','李四','王五','赵六'}
club_two={'李四','孙七','周八','王五'}
result_one=club_one | club_two
result_two=club_one & club_two
result_thr=club_one -club_two
result_fou=club_two -club_one
print(f"两个社团的所有成员（并集）：{result_one} ")
print(f"两个社团共同成员（交集）：{result_two }）")
print(f"仅在club_one的成员（差集s1-s2）：{result_thr }")
print(f"仅在club_two的成员（差集s2-s1）：{result_fou= }")
print("25计科15班陈汶琳")