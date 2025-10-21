"""
打包脚本
使用PyInstaller将程序打包为Windows可执行文件
"""
import os
import sys
import shutil
import subprocess


def build_exe():
    """打包为exe"""
    print("=" * 60)
    print("开始打包 LAN对讲机...")
    print("=" * 60)
    
    # PyInstaller命令
    cmd = [
        'pyinstaller',
        '--name=LAN对讲机',
        '--windowed',  # 无控制台窗口
        '--onefile',   # 打包成单个exe
        '--icon=NONE',  # 如果有图标文件可以指定
        '--add-data=config;config',  # 添加配置模块
        '--add-data=audio;audio',    # 添加音频模块
        '--add-data=network;network', # 添加网络模块
        '--add-data=ui;ui',          # 添加UI模块
        '--hidden-import=sounddevice',
        '--hidden-import=numpy',
        '--hidden-import=keyboard',
        '--hidden-import=pystray',
        '--hidden-import=PIL',
        '--hidden-import=PyQt6',
        '--clean',
        'main.py'
    ]
    
    try:
        # 执行打包
        result = subprocess.run(cmd, check=True)
        
        print("\n" + "=" * 60)
        print("✅ 打包完成！")
        print("=" * 60)
        print(f"可执行文件位置: dist/LAN对讲机.exe")
        print("=" * 60)
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ 打包失败: {e}")
        return False
    except FileNotFoundError:
        print("\n❌ 未找到 PyInstaller，请先安装: pip install pyinstaller")
        return False


def clean_build():
    """清理打包临时文件"""
    print("\n清理临时文件...")
    
    dirs_to_remove = ['build', '__pycache__']
    files_to_remove = ['LAN对讲机.spec']
    
    for dir_name in dirs_to_remove:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"  删除目录: {dir_name}")
    
    for file_name in files_to_remove:
        if os.path.exists(file_name):
            os.remove(file_name)
            print(f"  删除文件: {file_name}")
    
    print("清理完成！")


if __name__ == "__main__":
    if build_exe():
        # 询问是否清理临时文件
        while True:
            choice = input("\n是否清理打包临时文件？(y/n): ").lower()
            if choice == 'y':
                clean_build()
                break
            elif choice == 'n':
                print("保留临时文件")
                break
            else:
                print("请输入 y 或 n")

