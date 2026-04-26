scores=[]
for i in range(10):
    score=float(input(f"请第{i+1}位评委评分："))
    scores.append(score)
scores.sort()
final_scores=scores[1:-1]
average_score=sum(final_scores)/len(final_scores)
print(f"去掉最低分：{min(scores)}")
print(f"去掉最高分：{max(scores)}")
print(f"选手最终得分为：{average_score:.1f}")
print("计科15陈汶琳")
