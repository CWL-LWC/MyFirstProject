def bouncy_balls(height_0, n):
    if n == 1:
        distance_n = height_0
        height_n = height_0 * 0.52
    else:

        distance_n = height_0 + 2 * height_0 * 0.52 * (1 - 0.52**(n-1)) / (1 - 0.52)
        height_n = height_0 * (0.52 ** n)

    distance_n = round(distance_n, 2)
    height_n = round(height_n, 2)

    return (height_n, distance_n)

if __name__ == "__main__":
    height_0 = float(input("请输入小球初始高度（米）："))
    n = int(input("请输入落地次数n："))

    height_n, distance_n = bouncy_balls(height_0, n)

    print(f"第{n}次落地时，小球共经过{distance_n}米；第{n}次反弹高度为{height_n}米")
    print("25计科15陈汶琳")