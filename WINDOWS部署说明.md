# Windows 系统部署指南

本文档提供两种部署方式，请根据实际需求选择：

- **方式一（推荐）**：打包成 `.exe` 可执行文件，分发给没有 Python 环境的普通用户
- **方式二**：在 Windows 上安装 Python，直接运行源码（适合开发者或需要二次开发）

---

## 方式一：打包成 exe 可执行文件（推荐）

此方式最终生成一个独立的 `.exe` 文件，双击即可运行，无需安装 Python。

### 步骤 1：在 Windows 上安装 Python

1. 访问 [python.org](https://www.python.org/downloads/)
2. 下载 Python 3.10 或更高版本（推荐 3.11 / 3.12）
3. 安装时 **务必勾选** "Add Python to PATH"

验证安装：
```cmd
python --version
```

### 步骤 2：复制项目到 Windows

将整个 `执法笔录流水辅助生成系统/` 文件夹复制到 Windows 电脑，例如 `D:\project\执法笔录流水辅助生成系统\`

### 步骤 3：创建虚拟环境（推荐）

打开 CMD 或 PowerShell，进入项目目录：

```cmd
cd /d D:\project\执法笔录流水辅助生成系统

:: 创建虚拟环境
python -m venv .venv

:: 激活虚拟环境
.venv\Scripts\activate
```

### 步骤 4：安装依赖

确保在虚拟环境激活状态下（提示符前面有 `(.venv)`）：

```cmd
pip install -r requirements.txt
```

`requirements.txt` 内容：
```
openpyxl>=3.1.0
PySide6>=6.4.0
```

### 步骤 5：安装 PyInstaller

```cmd
pip install pyinstaller
```

### 步骤 6：打包

```cmd
pyinstaller -F -w --name 执法笔录流水辅助生成系统 main.py
```

参数说明：
- `-F`：打包成单个 exe 文件（非文件夹）
- `-w`：不显示控制台黑窗口（GUI程序推荐）
- `--name`：exe 文件名

### 步骤 7：获取可执行文件

打包完成后，exe 文件位于：
```
dist\执法笔录流水辅助生成系统.exe
```

将这个文件复制到任意位置即可直接双击运行。

> **注意**：单文件 exe 启动时会先解压到临时目录，首次启动可能稍慢（约 3-10 秒），后续正常。

---

## 方式二：源码运行（适合开发者）

### 步骤 1-4 同方式一

完成 Python 安装、项目复制、虚拟环境创建、依赖安装。

### 步骤 5：直接运行

在虚拟环境激活状态下：

```cmd
python main.py
```

或者创建快捷启动脚本 `启动.bat`：

```bat
@echo off
cd /d %~dp0
.venv\Scripts\python main.py
pause
```

双击 `启动.bat` 即可运行程序。

---

## 常见问题

### 1. 打包后 exe 文件很大（200MB+）

这是正常现象。PySide6 和 openpyxl 本身较大，且打包时会包含所有依赖。

如果需要减小体积，可以尝试：
```cmd
pyinstaller -F -w --name 执法笔录流水辅助生成系统 --exclude-module numpy --exclude-module pandas main.py
```
> 但本项目未使用 numpy/pandas，实际减小空间有限。

### 2. 打包后无法运行，提示缺少 dll

- 确保是在干净的虚拟环境中打包
- 尝试使用 `--clean` 参数重新打包：
```cmd
pyinstaller -F -w --clean --name 执法笔录流水辅助生成系统 main.py
```

### 3. 杀毒软件误报

PyInstaller 打包的 exe 有时会被某些杀毒软件误报。解决方案：
- 添加信任/白名单
- 或者使用 **方式二** 源码运行

### 4. 程序运行时闪退

使用 `-w` 参数打包会隐藏控制台，导致看不到错误信息。排查时可先不带 `-w` 打包：
```cmd
pyinstaller -F --name 执法笔录流水辅助生成系统 main.py
```
运行 `dist\执法笔录流水辅助生成系统.exe`，如有错误会在黑色控制台中显示。

---

## 分发建议

| 场景 | 推荐方式 |
|------|----------|
| 给同事/领导使用 | 方式一：打包成 exe |
| 自己开发调试 | 方式二：源码运行 |
| 需要频繁修改代码 | 方式二：源码运行 |
| 内网环境（无法联网） | 方式一：exe 或方式二提前安装好依赖 |

---

## 离线部署（无网络环境）

如果目标 Windows 电脑无法联网，可以在有网络的电脑上：

1. 完成方式一的全部步骤，打包出 exe
2. 直接复制 `dist\执法笔录流水辅助生成系统.exe` 到目标电脑运行

或者源码方式离线安装依赖：
```cmd
:: 在有网络的电脑上下载依赖包
pip download -r requirements.txt -d packages/

:: 将 packages 文件夹复制到目标电脑
:: 在目标电脑上
pip install --no-index --find-links=packages -r requirements.txt
```
