@echo off
chcp 65001 >nul
echo ╔═══════════════════════════════════════════════════╗
echo ║     LAN对讲机 - 启动脚本                          ║
echo ╚═══════════════════════════════════════════════════╝
echo.

REM 快速检查关键依赖
python -c "import PyQt6" 2>nul
if %errorlevel% neq 0 (
    echo ❌ 缺少必需依赖：PyQt6
    echo.
    echo 请先运行：install_dependencies.bat
    echo 或执行：pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)

echo 正在启动程序...
echo.

python main.py

if %errorlevel% neq 0 (
    echo.
    echo ═══════════════════════════════════════════════════
    echo ❌ 程序运行出错
    echo.
    echo 可能的原因：
    echo   1. Python未安装或未添加到PATH
    echo   2. 依赖包未完整安装
    echo   3. 程序代码错误
    echo.
    echo 排查步骤：
    echo   1. 运行：python check_dependencies.py
    echo   2. 检查是否有错误信息
    echo   3. 查看 troubleshooting.md 故障排除指南
    echo ═══════════════════════════════════════════════════
    pause
)

