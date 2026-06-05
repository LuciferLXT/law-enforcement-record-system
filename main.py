"""
执法笔录流水辅助生成系统
入口程序
"""
import sys
import os

# 将项目目录添加到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from qt_compat import QApplication, setup_highdpi
from controllers.main_controller import MainController


def main():
    # 启用高DPI支持（PySide6下生效）
    setup_highdpi(None)
    
    app = QApplication(sys.argv)
    app.setApplicationName("执法笔录流水辅助生成系统")
    app.setApplicationVersion("1.0.0")
    
    controller = MainController()
    controller.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
