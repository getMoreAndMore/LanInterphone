"""
依赖检查工具 - 检查所有必需的依赖是否已安装
"""
import sys
import io

# 设置UTF-8输出
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("="*70)
print("LAN对讲机 - 依赖检查工具")
print("="*70)

# 必需的依赖列表
required_packages = {
    'PyQt6': '6.6.0',
    'sounddevice': '0.4.6',
    'numpy': '1.24.0',
    'keyboard': '0.13.5',
    'pystray': '0.19.0',
    'Pillow': '10.0.0',
    'pywin32': '306'
}

print("\n检查已安装的依赖...")
print("-"*70)

all_installed = True
missing_packages = []
outdated_packages = []

for package_name, min_version in required_packages.items():
    try:
        # 特殊处理 Pillow
        if package_name == 'Pillow':
            import PIL
            module = PIL
            version = PIL.__version__
        # 特殊处理 pywin32
        elif package_name == 'pywin32':
            try:
                import win32api
                version = "已安装"
                module = win32api
            except ImportError:
                raise ImportError("pywin32 未安装")
        else:
            module = __import__(package_name)
            version = getattr(module, '__version__', '未知版本')
        
        print(f"[OK] {package_name:<15} 版本: {version}")
        
    except ImportError:
        print(f"[FAIL] {package_name:<15} 未安装 ⚠️")
        all_installed = False
        missing_packages.append(package_name)
    except Exception as e:
        print(f"[WARN] {package_name:<15} 检查失败: {e}")

print("-"*70)

if all_installed:
    print("\n✓ 所有依赖都已正确安装！")
    print("\n你可以运行程序了:")
    print("  python main.py")
else:
    print(f"\n✗ 缺少 {len(missing_packages)} 个依赖包")
    print("\n缺少的包:")
    for pkg in missing_packages:
        print(f"  - {pkg}")
    
    print("\n请运行以下命令安装缺少的依赖:")
    print("="*70)
    print("pip install -r requirements.txt")
    print("="*70)
    print("\n或者单独安装:")
    for pkg in missing_packages:
        print(f"pip install {pkg}")

# 检查 Python 版本
print(f"\nPython 版本: {sys.version}")
major, minor = sys.version_info[:2]
if major == 3 and minor >= 8:
    print("[OK] Python 版本符合要求 (3.8+)")
else:
    print(f"[WARN] 建议使用 Python 3.8 或更高版本")

print("\n" + "="*70)
print("检查完成！")
print("="*70)

# 如果缺少依赖，提供安装建议
if missing_packages:
    print("\n💡 安装建议:")
    print("\n方法1（推荐）：")
    print("  双击运行: install_dependencies.bat")
    print("\n方法2：")
    print("  pip install -r requirements.txt")
    print("\n方法3：")
    print("  pip install PyQt6 sounddevice numpy keyboard pystray Pillow pywin32")
    print("\n如果安装速度慢，可以使用国内镜像:")
    print("  pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple")

