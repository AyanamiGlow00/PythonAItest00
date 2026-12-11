import turtle  # 导入 turtle（海龟绘图）库，后面用的画布、画笔都来自它

COLORS = ["#0081C8", "#000000", "#EE334E", "#FCB131", "#00A651"]  # 五个环的颜色：蓝、黑、红、黄、绿（#RRGGBB 是十六进制颜色）
RADIUS = 60  # 圆环的半径是 60 像素
DX = 115  # 左右相邻圆心的横向距离（小于 2*RADIUS，所以环之间会微微重叠）
DY = 68  # 上排与下排圆心的纵向距离
CENTERS = [(-DX, 0), (0, 0), (DX, 0), (-DX / 2, -DY), (DX / 2, -DY)]  # 5 个圆心的坐标 (x, y)，原点在画布中央，x 向右为正、y 向上为正

screen = turtle.Screen()  # 创建一个绘图窗口（画布）
screen.title("Olympic Rings")  # 设置窗口标题栏上显示的文字

pen = turtle.Turtle()  # 创建一支画笔（海龟），所有线条都由它画出
pen.hideturtle()  # 隐藏海龟图标，让画面上只留下线条
pen.pensize(5)  # 画笔粗细设为 5 像素
pen.speed(0)  # 绘图速度：0 表示最快（瞬间画完），1 最慢、10 最快

for color, (x, y) in zip(COLORS, CENTERS):  # zip 把颜色和圆心一一配对，循环 5 次画 5 个环
    pen.penup()  # 抬笔：移动时不会在画布上留下痕迹
    pen.goto(x, y - RADIUS)  # 移动到圆心正下方一个半径处，这里是画圆的起始点
    pen.setheading(0)  # 让笔朝向右边（0 度），保证每次画圆的方向一致
    pen.pendown()  # 落笔：从当前位置开始绘制线条
    pen.pencolor(color)  # 把画笔颜色换成当前这个环的颜色
    pen.circle(RADIUS)  # 逆时针画一个半径为 RADIUS 的圆（圆心在当前点左上方）

screen.mainloop()  # 进入事件循环，让窗口一直开着，直到你手动关闭它
#测试提交