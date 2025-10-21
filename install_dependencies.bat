@echo off
chcp 65001 >nul
echo ╔═══════════════════════════════════════════════════╗
echo ║     LAN对讲机 - 依赖安装脚本                      ║
echo ╚═══════════════════════════════════════════════════╝
echo.
echo 正在安装依赖包...
echo.

pip install -r requirements.txt

echo.
echo ═══════════════════════════════════════════════════
if %errorlevel% equ 0 (
    echo ✅ 依赖安装完成！
    echo.
    echo 现在可以运行：python main.py
) else (
    echo ❌ 依赖安装失败，请检查错误信息
)
echo ═══════════════════════════════════════════════════
echo.
pause

