import tkinter
import random

# 游戏基础设置
GAME_SPEED = 100  # 游戏速度，数字越小越快
UNIT_SIZE = 20   # 蛇和食物的大小
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600

# 蛇类
class Snake:
    def __init__(self):
        self.body = []  # 蛇身体坐标列表
        self.direction = 'right'  # 初始方向

        # 初始生成3节身体
        for i in range(3):
            x = WINDOW_WIDTH / 2 - i * UNIT_SIZE
            y = WINDOW_HEIGHT / 2
            self.body.append((x, y))

    def move(self):
        """蛇移动：头部朝方向前进，尾部删除"""
        head_x, head_y = self.body[0]

        if self.direction == 'up':
            new_head = (head_x, head_y - UNIT_SIZE)
        elif self.direction == 'down':
            new_head = (head_x, head_y + UNIT_SIZE)
        elif self.direction == 'left':
            new_head = (head_x - UNIT_SIZE, head_y)
        elif self.direction == 'right':
            new_head = (head_x + UNIT_SIZE, head_y)

        self.body.insert(0, new_head)  # 新头部
        self.body.pop()  # 删除尾部

    def grow(self):
        """吃到食物，身体变长"""
        self.body.append(self.body[-1])

# 游戏主类
class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("贪吃蛇游戏")
        self.root.resizable(False, False)

        # 画布
        self.canvas = tkinter.Canvas(root, bg="black", width=WINDOW_WIDTH, height=WINDOW_HEIGHT)
        self.canvas.pack()

        self.snake = Snake()
        self.food = None
        self.score = 0
        self.game_over = False

        self.create_food()
        self.bind_keys()
        self.run_game()

    def create_food(self):
        """随机生成食物"""
        while True:
            x = random.randint(0, (WINDOW_WIDTH - UNIT_SIZE) // UNIT_SIZE) * UNIT_SIZE
            y = random.randint(0, (WINDOW_HEIGHT - UNIT_SIZE) // UNIT_SIZE) * UNIT_SIZE
            self.food = (x, y)
            if self.food not in self.snake.body:
                break

    def bind_keys(self):
        """绑定方向键控制"""
        self.root.bind("<Up>", lambda e: self.change_direction("up"))
        self.root.bind("<Down>", lambda e: self.change_direction("down"))
        self.root.bind("<Left>", lambda e: self.change_direction("left"))
        self.root.bind("<Right>", lambda e: self.change_direction("right"))

    def change_direction(self, new_dir):
        """防止蛇直接反向掉头"""
        if (new_dir == "up" and self.snake.direction != "down" or
            new_dir == "down" and self.snake.direction != "up" or
            new_dir == "left" and self.snake.direction != "right" or
            new_dir == "right" and self.snake.direction != "left"):
            self.snake.direction = new_dir

    def check_collisions(self):
        """碰撞检测：撞墙 / 撞自己"""
        head = self.snake.body[0]
        x, y = head

        # 撞墙
        if x < 0 or x >= WINDOW_WIDTH or y < 0 or y >= WINDOW_HEIGHT:
            self.game_over = True

        # 撞自己
        if head in self.snake.body[1:]:
            self.game_over = True

    def check_food(self):
        """吃到食物"""
        if self.snake.body[0] == self.food:
            self.snake.grow()
            self.score += 10
            self.create_food()

    def draw(self):
        """绘制蛇、食物、分数"""
        self.canvas.delete(tkinter.ALL)

        # 画蛇
        for x, y in self.snake.body:
            self.canvas.create_rectangle(
                x, y, x + UNIT_SIZE, y + UNIT_SIZE,
                fill="green", outline="white"
            )

        # 画食物
        fx, fy = self.food
        self.canvas.create_oval(
            fx, fy, fx + UNIT_SIZE, fy + UNIT_SIZE,
            fill="red", outline="white"
        )

        # 画分数
        self.canvas.create_text(
            50, 20, text=f"分数: {self.score}",
            fill="white", font=("Arial", 16)
        )

        # 游戏结束文字
        if self.game_over:
            self.canvas.create_text(
                WINDOW_WIDTH/2, WINDOW_HEIGHT/2,
                text="游戏结束！", fill="red", font=("Arial", 30)
            )
            self.canvas.create_text(
                WINDOW_WIDTH/2, WINDOW_HEIGHT/2 + 40,
                text=f"最终得分: {self.score}", fill="white", font=("Arial", 20)
            )

    def run_game(self):
        if not self.game_over:
            self.snake.move()
            self.check_food()
            self.check_collisions()
            self.draw()

        # 循环刷新
        self.root.after(GAME_SPEED, self.run_game)

# 启动游戏
if __name__ == "__main__":
    window = tkinter.Tk()
    game = SnakeGame(window)
    window.mainloop()