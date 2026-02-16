# Classic Snake Game (Pygame Edition)

这是一个使用 Python 和 Pygame 开发的经典贪吃蛇游戏。它不仅还原了经典的玩法，还增加了现代化的设置选项，如分辨率调整、颜色主题切换和不同难度等级。

## ✨ 特性 (Features)

- **经典玩法**：控制蛇吃掉食物，身体变长，避免撞到墙壁或自己。
- **自定义设置**：
  - **速度/难度**：提供 5 种不同的速度等级。
  - **颜色主题**：支持自定义背景颜色和蛇的颜色（如经典诺基亚绿、黑白等）。
  - **分辨率**：支持多种窗口分辨率调整 (e.g., 640x480, 800x600, 1280x720)。
- **本地排行榜**：记录并保存最高分 (`highscore.txt`)。
- **独立运行**：已打包为 `.exe` 可执行文件，无需安装环境即可运行。

## 📁 项目结构 (Directory Structure)

```
Project_Snack/
├── main.py              # 游戏程序入口
├── config.py            # 全局配置参数 (颜色、分辨率常量等)
├── requirements.txt     # 项目依赖列表
├── .gitignore           # Git 忽略规则
├── game/
│   ├── __init__.py
│   └── snake_game.py    # 核心游戏逻辑类 (SnakeGame)
├── utils/
│   ├── __init__.py
│   └── helpers.py       # 辅助函数 (文本绘制、排行榜读写)
├── dist/                # 打包后的可执行文件存放目录
│   └── SnakeGame.exe
└── highscore.txt        # 最高分记录文件 (自动生成)
```

## 🚀 如何运行 (How to Run)

### 方式一：直接运行可执行文件 (无需 Python 环境)
进入 `dist/` 文件夹，双击运行 `SnakeGame.exe` 即可开始游戏。
8+ 环境。

1. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```bash
   pip install pygame
   ```

2. **运行游戏**
   在项目根目录下运行：
   ```bash
   python main.py
   ```

## 🎮 操作说明 (Controls)

- **方向键 (↑ ↓ ← →)**：控制蛇的移动方向。
- **ESC**：在游戏中暂停 / 在菜单中返回上一级。
- **Enter / 回车**：确认选择。

## 🛠️ 打包指南 (Build Guide)

本项目使用 `PyInstaller` 将 Python 脚本打包为独立的可执行文件。

### 1. 准备环境
确保已安装所有依赖包及打包工具：
```bash
pip install -r requirements.txt
```

### 2. 执行打包
在项目根目录下运行以下命令：
```bash
pyinstaller --onefile --noconsole --name "SnakeGame" --paths=. main.py
```

### 3. 获取产物
打包完成后，可在 `dist/` 目录下找到生成的 `SnakeGame.exe` 文件。

> **注意**：
> - `--onefile`：生成单个可执行文件。
> - `--noconsole`：运行时不显示控制台窗口（如果需要调试，可去掉此参数）。
> - `--paths=.`：确保 PyInstaller 能正确找到项目目录下的模块。
> - 如果遇到 DLL 缺失错误（如 `libexpat.dll`），可能需要手动使用 `--add-binary` 参数指定路径，或检查 Python 环境配置。
