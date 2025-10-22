@echo off
chcp 65001 >nul
echo ╔═══════════════════════════════════════════════════╗
echo ║     LAN对讲机 - 一键构建脚本                      ║
echo ║     主程序 + 安装程序 自动构建                    ║
echo ╚═══════════════════════════════════════════════════╝
echo.
echo [信息] 开始构建，请稍候...
echo.

python build.py

echo.
echo [完成] 构建脚本执行完毕
echo.
pause

