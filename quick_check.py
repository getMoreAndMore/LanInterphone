"""
Quick check script - Run this on your other computer
"""
print("\n" + "="*60)
print("Quick Audio Settings Check")
print("="*60 + "\n")

# Check 1: Code files
print("1. Checking code files...")
import os
if os.path.exists('ui/main_window.py'):
    with open('ui/main_window.py', 'r', encoding='utf-8') as f:
        content = f.read()
        if '音频设置' in content and 'QTabWidget' in content:
            print("   [OK] UI code is updated")
        else:
            print("   [FAIL] UI code is NOT updated!")
            print("   >> Run: git pull")
else:
    print("   [FAIL] ui/main_window.py not found!")

# Check 2: Config
print("\n2. Checking config...")
try:
    from config.config_manager import ConfigManager
    cm = ConfigManager()
    has_audio = all([
        cm.get('sample_rate') is not None,
        cm.get('playback_blocksize') is not None
    ])
    if has_audio:
        print(f"   [OK] Config has audio params")
        print(f"   - sample_rate: {cm.get('sample_rate')}")
        print(f"   - playback_blocksize: {cm.get('playback_blocksize')}")
    else:
        print("   [FAIL] Config missing audio params!")
        print("   >> Delete ~/.walkietalkie and restart")
except Exception as e:
    print(f"   [FAIL] Error: {e}")

# Check 3: Try creating dialog
print("\n3. Checking dialog...")
try:
    import sys
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    from ui.main_window import SettingsDialog
    dialog = SettingsDialog(config=cm.config)
    
    # Count tabs
    tab_count = 0
    for child in dialog.children():
        if child.__class__.__name__ == 'QTabWidget':
            tab_count = child.count()
            break
    
    if tab_count == 2:
        print(f"   [OK] Dialog has {tab_count} tabs (Basic + Audio)")
    elif tab_count == 1:
        print(f"   [FAIL] Dialog only has {tab_count} tab!")
        print("   >> Code not updated, run: git pull")
    else:
        print(f"   [WARN] Unexpected tab count: {tab_count}")
        
except Exception as e:
    print(f"   [FAIL] Error: {e}")

print("\n" + "="*60)
print("Check Complete!")
print("="*60 + "\n")
print("If you see [FAIL], please:")
print("1. Run: git pull")
print("2. Delete all __pycache__ folders")
print("3. Restart the program")
print()

