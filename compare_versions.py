"""
版本对比工具 - 在两台电脑上都运行此脚本，对比输出
"""
import os
import hashlib
import sys
import io

# 设置UTF-8输出
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("="*70)
print("版本对比工具")
print("="*70)

def get_file_info(filepath):
    """获取文件信息"""
    if not os.path.exists(filepath):
        return None
    
    with open(filepath, 'rb') as f:
        content = f.read()
        md5 = hashlib.md5(content).hexdigest()
        size = len(content)
    
    mtime = os.path.getmtime(filepath)
    from datetime import datetime
    mtime_str = datetime.fromtimestamp(mtime).strftime('%Y-%m-%d %H:%M:%S')
    
    return {
        'size': size,
        'md5': md5[:8],  # 只显示前8位
        'mtime': mtime_str
    }

# 关键文件列表
key_files = [
    'ui/main_window.py',
    'config/config_manager.py',
    'audio/audio_manager.py',
    'main.py'
]

print("\n关键文件信息：")
print("-"*70)
print(f"{'文件':<30} {'大小':<10} {'MD5':<10} {'修改时间':<20}")
print("-"*70)

for filepath in key_files:
    info = get_file_info(filepath)
    if info:
        print(f"{filepath:<30} {info['size']:<10} {info['md5']:<10} {info['mtime']:<20}")
    else:
        print(f"{filepath:<30} {'不存在':<10}")

# 检查关键代码片段
print("\n关键代码检查：")
print("-"*70)

checks = [
    ('ui/main_window.py', 'tab_widget.addTab(audio_tab, "音频设置")', '音频标签页'),
    ('ui/main_window.py', 'self.sample_rate_combo = QComboBox()', '采样率控件'),
    ('ui/main_window.py', 'QTabWidget', '标签页控件导入'),
    ('config/config_manager.py', '"sample_rate": 16000', '采样率配置'),
    ('config/config_manager.py', '"playback_blocksize": 16', '播放块大小配置'),
    ('audio/audio_manager.py', 'record_blocksize: int = None', '录音块参数'),
    ('audio/audio_manager.py', 'playback_blocksize: int = 16', '播放块参数'),
    ('main.py', 'record_blocksize=self.config_manager.get', 'main使用配置')
]

all_ok = True
for filepath, code_snippet, description in checks:
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            if code_snippet in content:
                print(f"[OK] {description:<25} ({filepath})")
            else:
                print(f"[FAIL] {description:<25} ({filepath})")
                all_ok = False
    else:
        print(f"[MISS] {description:<25} ({filepath} 不存在)")
        all_ok = False

# Git 信息
print("\nGit 信息：")
print("-"*70)
try:
    import subprocess
    
    # 当前分支
    branch = subprocess.check_output(['git', 'branch', '--show-current'], 
                                    stderr=subprocess.DEVNULL).decode().strip()
    print(f"当前分支: {branch}")
    
    # 最后一次提交
    last_commit = subprocess.check_output(['git', 'log', '-1', '--oneline'], 
                                         stderr=subprocess.DEVNULL).decode().strip()
    print(f"最后提交: {last_commit}")
    
    # 是否有未提交的更改
    status = subprocess.check_output(['git', 'status', '--short'], 
                                    stderr=subprocess.DEVNULL).decode().strip()
    if status:
        print(f"未提交更改: 有 ({len(status.splitlines())} 个文件)")
    else:
        print(f"未提交更改: 无")
        
    # 与远程的差异
    try:
        behind = subprocess.check_output(['git', 'rev-list', '--count', 'HEAD..origin/master'],
                                        stderr=subprocess.DEVNULL).decode().strip()
        if behind and int(behind) > 0:
            print(f"落后远程: {behind} 个提交 ⚠️")
        else:
            print(f"落后远程: 无")
    except:
        print(f"落后远程: 无法检查")
        
except Exception as e:
    print(f"无法获取Git信息: {e}")

# Python 环境
print("\nPython 环境：")
print("-"*70)
print(f"Python版本: {sys.version.split()[0]}")
try:
    from PyQt6.QtCore import PYQT_VERSION_STR
    print(f"PyQt6版本: {PYQT_VERSION_STR}")
except:
    print(f"PyQt6版本: 未安装或无法导入")

# 配置文件
print("\n配置文件：")
print("-"*70)
try:
    from pathlib import Path
    config_file = Path.home() / ".walkietalkie" / "config.json"
    if config_file.exists():
        print(f"配置文件: 存在 ({config_file})")
        with open(config_file, 'r', encoding='utf-8') as f:
            import json
            config = json.load(f)
            audio_keys = ['sample_rate', 'playback_blocksize', 'record_blocksize']
            for key in audio_keys:
                if key in config:
                    print(f"  {key}: {config[key]}")
                else:
                    print(f"  {key}: 缺失 ⚠️")
    else:
        print(f"配置文件: 不存在")
except Exception as e:
    print(f"无法读取配置: {e}")

print("\n" + "="*70)
if all_ok:
    print("[OK] 所有关键代码都存在")
else:
    print("[FAIL] 部分关键代码缺失，需要更新代码！")
print("="*70)

print("\n请将此输出保存并在两台电脑上对比")
print("特别注意：")
print("  1. 文件大小和MD5是否相同")
print("  2. [FAIL] 标记的缺失项")
print("  3. Git落后远程的提示")

