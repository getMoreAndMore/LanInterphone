"""
完整的安装程序构建脚本
将目录版（包含所有依赖）和安装向导打包成一个安装程序
"""
import os
import sys
import shutil
import subprocess


def check_requirements():
    """检查必要的文件和目录"""
    print("=" * 60)
    print("检查必要文件...")
    print("=" * 60)
    
    requirements = []
    
    # 检查目录版是否存在
    app_dir = os.path.join('dist', 'LAN对讲机')
    if not os.path.exists(app_dir):
        requirements.append(f"[X] 缺少目录版：{app_dir}")
        print(f"[错误] 未找到目录版程序: {app_dir}")
        print("       请先运行 build_stable.py 生成目录版")
    else:
        print(f"[OK] 找到目录版: {app_dir}")
    
    # 检查安装向导脚本
    if not os.path.exists('installer_wizard.py'):
        requirements.append("[X] 缺少 installer_wizard.py")
        print("[错误] 未找到 installer_wizard.py")
    else:
        print("[OK] 找到安装向导脚本")
    
    # 检查icon.ico
    if not os.path.exists('icon.ico'):
        print("[警告] 未找到 icon.ico，安装程序将使用默认图标")
    else:
        print("[OK] 找到图标文件")
    
    if requirements:
        print("\n缺少必要文件：")
        for req in requirements:
            print(f"  {req}")
        return False
    
    print("\n所有必要文件检查完成！\n")
    return True


def create_installer_package():
    """创建安装程序包"""
    print("=" * 60)
    print("步骤 1/2: 准备安装包...")
    print("=" * 60)
    
    # 创建临时目录
    temp_dir = 'installer_package'
    if os.path.exists(temp_dir):
        print(f"清理旧的临时目录: {temp_dir}")
        shutil.rmtree(temp_dir)
    
    os.makedirs(temp_dir)
    print(f"创建临时目录: {temp_dir}")
    
    # 创建 app_files 子目录，存放要安装的程序文件
    app_files_dir = os.path.join(temp_dir, 'app_files')
    os.makedirs(app_files_dir)
    
    # 复制目录版到 app_files
    print("\n复制程序文件...")
    source_dir = os.path.join('dist', 'LAN对讲机')
    
    # 使用shutil.copytree复制整个目录
    for item in os.listdir(source_dir):
        src_path = os.path.join(source_dir, item)
        dst_path = os.path.join(app_files_dir, item)
        
        if os.path.isdir(src_path):
            shutil.copytree(src_path, dst_path)
            print(f"  复制目录: {item}")
        else:
            shutil.copy2(src_path, dst_path)
            print(f"  复制文件: {item}")
    
    # 复制安装向导脚本
    shutil.copy2('installer_wizard.py', temp_dir)
    print("[+] 复制安装向导脚本")
    
    # 复制图标（如果存在）
    if os.path.exists('icon.ico'):
        shutil.copy2('icon.ico', temp_dir)
        print("[+] 复制图标文件")
    
    print(f"\n安装包准备完成: {temp_dir}")
    return temp_dir


def build_installer_exe(package_dir):
    """打包安装程序为exe"""
    print("\n" + "=" * 60)
    print("步骤 2/2: 打包安装程序...")
    print("=" * 60)
    
    # PyInstaller命令
    cmd = [
        'pyinstaller',
        '--onefile',
        '--windowed',
        '--name=LAN对讲机_Setup',
        '--clean',
        '--noconfirm',
    ]
    
    # 添加图标
    if os.path.exists('icon.ico'):
        cmd.append('--icon=icon.ico')
    
    # 添加数据文件（整个app_files目录）
    cmd.append(f'--add-data={os.path.join(package_dir, "app_files")};app_files')
    
    # 如果icon.ico在package_dir中
    icon_in_package = os.path.join(package_dir, 'icon.ico')
    if os.path.exists(icon_in_package):
        cmd.append(f'--add-data={icon_in_package};.')
    
    # 添加源文件
    cmd.append(os.path.join(package_dir, 'installer_wizard.py'))
    
    print(f"\n执行命令:")
    print(' '.join(cmd))
    print()
    
    try:
        result = subprocess.run(cmd, check=True)
        
        print("\n" + "=" * 60)
        print("[成功] 安装程序打包完成！")
        print("=" * 60)
        
        # 检查生成的安装程序
        setup_exe = os.path.join('dist', 'LAN对讲机_Setup.exe')
        if os.path.exists(setup_exe):
            file_size = os.path.getsize(setup_exe) / (1024 * 1024)
            print(f"\n安装程序位置: dist\\LAN对讲机_Setup.exe")
            print(f"文件大小: {file_size:.2f} MB")
            print("=" * 60)
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"\n[错误] 打包失败: {e}")
        return False
    except FileNotFoundError:
        print("\n[错误] 未找到 PyInstaller，请先安装:")
        print("       pip install pyinstaller")
        return False


def cleanup(package_dir):
    """清理临时文件"""
    print("\n清理临时文件...")
    
    # 清理临时目录
    if os.path.exists(package_dir):
        shutil.rmtree(package_dir)
        print(f"  删除临时目录: {package_dir}")
    
    # 清理PyInstaller生成的spec文件
    spec_file = 'LAN对讲机_Setup.spec'
    if os.path.exists(spec_file):
        os.remove(spec_file)
        print(f"  删除spec文件: {spec_file}")
    
    # 清理build目录
    if os.path.exists('build'):
        shutil.rmtree('build')
        print(f"  删除build目录: build")
    
    print("清理完成！")


def main():
    """主函数"""
    print("\n")
    print("╔══════════════════════════════════════════════════════════╗")
    print("║       LAN对讲机 - 完整安装程序构建工具                  ║")
    print("║       包含所有依赖的专业安装向导                         ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()
    
    # 1. 检查必要文件
    if not check_requirements():
        print("\n[失败] 缺少必要文件，无法继续")
        print("\n请先运行以下命令生成目录版：")
        print("  python build_stable.py")
        sys.exit(1)
    
    # 2. 创建安装包
    package_dir = create_installer_package()
    if not package_dir:
        print("\n[失败] 创建安装包失败")
        sys.exit(1)
    
    # 3. 打包安装程序
    if not build_installer_exe(package_dir):
        print("\n[失败] 打包安装程序失败")
        cleanup(package_dir)
        sys.exit(1)
    
    # 4. 清理临时文件
    cleanup(package_dir)
    
    # 完成
    print("\n" + "=" * 60)
    print("[完成] 安装程序构建成功！")
    print("=" * 60)
    
    print("\n生成的文件：")
    print("  dist\\LAN对讲机_Setup.exe - 完整安装程序")
    
    print("\n安装程序特性：")
    print("  [+] 包含所有依赖，用户无需安装Python")
    print("  [+] 专业的安装向导界面（已优化窗口大小）")
    print("  [+] 支持自定义安装路径")
    print("  [+] 自动创建快捷方式")
    print("  [+] 支持开机自启动")
    print("  [+] 完整的卸载功能")
    print("  [+] 注册到系统（添加/删除程序）")
    print("  [+] 按钮始终可见，不会被遮挡")
    
    print("\n使用说明：")
    print("  1. 将 LAN对讲机_Setup.exe 分发给用户")
    print("  2. 用户双击运行，按向导提示安装")
    print("  3. 安装完成后可直接使用，无需配置")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n操作已取消")
        sys.exit(0)
    except Exception as e:
        print(f"\n[错误] 发生异常: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

