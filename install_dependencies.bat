@echo off
chcp 65001 >nul
echo ╔═══════════════════════════════════════════════════╗
echo ║     LAN对讲机 - 依赖安装脚本                      ║
echo ╚═══════════════════════════════════════════════════╝
echo.
echo 正在检查Python环境...
python --version
if %errorlevel% neq 0 (
    echo ❌ Python未安装或未添加到PATH
    echo 请先安装Python 3.8或更高版本
    pause
    exit /b 1
)
echo.

echo 正在安装依赖包...
echo 这可能需要几分钟，请耐心等待...
echo.
echo 必需的包：
echo   - PyQt6     (图形界面)
echo   - sounddevice (音频处理)
echo   - numpy     (数值计算)
echo   - keyboard  (快捷键监听)
echo   - pystray   (系统托盘)
echo   - Pillow    (图标处理)
echo   - pywin32   (Windows集成)
echo.

pip install -r requirements.txt

echo.
echo ═══════════════════════════════════════════════════
if %errorlevel% equ 0 (
    echo ✅ 依赖安装完成！
    echo.
    echo 运行依赖检查：
    python check_dependencies.py
    echo.
    echo 如果所有依赖都显示 [OK]，可以运行：
    echo   python main.py
    echo 或双击：run.bat
) else (
    echo ❌ 依赖安装失败！
    echo.
    echo 可能的原因：
    echo   1. 网络连接问题
    echo   2. pip版本过旧
    echo   3. 权限不足
    echo.
    echo 尝试解决方案：
    echo   1. 升级pip：python -m pip install --upgrade pip
    echo   2. 使用国内镜像：
    echo      pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
    echo   3. 以管理员身份运行此脚本
)
echo ═══════════════════════════════════════════════════
echo.
pause

