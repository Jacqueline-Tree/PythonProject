# 知识点
# 安装Python，文件夹名不要有中文、不要有空格。
# win+R调出运行cmd。在文件夹窗口路径上输入cmd，直接打开.py文件夹命令行；
# python命令测试安装成功与否，exit()退出命令行。
# 先卸载 Python，再卸载 Python Launcher。
#
# 卸载Python
# 问题：电脑里原来有python 3.12和python 3.12.9(64-bit)和python launcher, 先卸载了python 3.12，再卸载python 3.12.9(64-bit)就报错了、无法卸载，现在该怎么办？我要安装python 3.12.10版本。
# 解答：
# 1、去官网下载 和你现在报错的一模一样版本： 下载 Python 3.12.9 64-bit 安装包
# 2、下载完后： 右键安装包 → 以管理员身份运行，它会检测到已安装，出现三个选项：Modify / Repair / Uninstall，先点 Repair（修复），等它跑完。
# 3、修复完，再打开这个安装包，再选 Uninstall（卸载）。这次大概率能正常卸载掉 3.12.9。
# 4、卸载 Python Launcher：在 “设置→应用” 或 “控制面板→程序和功能” 里，找到 Python Launcher for Windows，右键卸载。（现在卸载它就没问题了）
# 5、重启电脑（必须）。
#
# 永久免费的普通PyCharm够初学用。
#
# 升级软件
# 问题：已经安装了PYTHON和PYCHARM,现在要升级PYTHON的版本，那么可以直接卸裁旧版PYTHON安装新版python吗？PYCHARM不动可以吗？还是说PYCHARM也要卸载重装？
# 解答：可以直接卸载旧版 Python，安装新版 Python，PyCharm 完全不用卸载重装！
# 安全升级步骤：
# 第一步：先确认 PyCharm 没开着。
# 第二步：卸载旧版 Python。
# 第三步：安装新版 Python。去 Python 官网下载你想要的新版本（比如 3.11 或 3.12），安装时一定要再次勾选「Add Python.exe to PATH」！ 这是最关键的一步，不然 PyCharm 找不到新版 Python。
# 第四步：在 PyCharm 里设置使用新版 Python。
# 1、打开 PyCharm，打开你的项目
# 2、点击顶部菜单栏的 File → Settings（Windows 快捷键 Ctrl+Alt+S）
# 3、在左边的菜单里找到 Project: 你的项目名 → Python Interpreter
# 4、点击右上角的齿轮图标，选择 Add...
# 5、在弹出的窗口里，左边选择 System Interpreter，PyCharm 会自动识别你刚安装的新版 Python，选中它，点击 OK
# 6、回到设置界面，把这个新版 Python 设置为当前项目的解释器，点击 Apply → OK 搞定！现在你的 PyCharm 就已经用上新版 Python 了。

# shift+alt+句号，调大字体；shift+alt+逗号，调小字体

print("Hello World")
print("Hello Python")
print("------------------")
