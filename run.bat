@echo off
chcp 65001 >nul
echo ╔═══════════════════════════════════════════════════╗
echo ║     LAN对讲机 - 启动脚本                          ║
echo ╚═══════════════════════════════════════════════════╝
echo.

python main.py

if %errorlevel% neq 0 (
    echo.
    echo ═══════════════════════════════════════════════════
    echo ❌ 程序运行出错
    echo.
    echo 可能的原因：
    echo   1. Python未安装或未添加到PATH
    echo   2. 依赖包未安装（运行 install_dependencies.bat）
    echo   3. 程序代码错误
    echo ═══════════════════════════════════════════════════
    pause
)

