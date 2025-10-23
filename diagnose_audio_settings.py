"""
Audio Settings Diagnostic Tool
Run this on your other computer to diagnose the issue
"""
import sys
import os
import io

# Set UTF-8 encoding for output
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("="*70)
print("Audio Settings Diagnostic Tool")
print("="*70)

# Check 1: Check if key files exist
print("\n[Check 1] Key Files Existence")
files_to_check = [
    "ui/main_window.py",
    "config/config_manager.py",
    "audio/audio_manager.py"
]

for file_path in files_to_check:
    if os.path.exists(file_path):
        print(f"  [OK] {file_path} exists")
    else:
        print(f"  [FAIL] {file_path} does NOT exist!")

# Check 2: Check ConfigManager
print("\n[Check 2] ConfigManager")
try:
    from config.config_manager import ConfigManager
    cm = ConfigManager()
    print("  [OK] ConfigManager imported successfully")
    
    # Check audio parameters
    audio_params = {
        'sample_rate': cm.get('sample_rate'),
        'playback_blocksize': cm.get('playback_blocksize'),
        'record_blocksize': cm.get('record_blocksize')
    }
    
    print(f"  Config file path: {cm.config_file}")
    print(f"  Audio parameters:")
    for key, value in audio_params.items():
        if value is not None or key == 'record_blocksize':
            print(f"    [OK] {key}: {value}")
        else:
            print(f"    [WARN] {key}: Missing (old config?)")
    
except Exception as e:
    print(f"  [FAIL] Import failed: {e}")
    import traceback
    traceback.print_exc()

# Check 3: Check UI code
print("\n[Check 3] UI Code")
try:
    with open('ui/main_window.py', 'r', encoding='utf-8') as f:
        content = f.read()
    
    checks = [
        ('tab_widget.addTab(audio_tab, "音频设置")', "Audio tab addition"),
        ('self.sample_rate_combo = QComboBox()', "Sample rate control"),
        ('self.playback_blocksize_spin = QSpinBox()', "Playback blocksize control"),
        ('self.record_blocksize_spin = QSpinBox()', "Record blocksize control"),
        ('QTabWidget', "Tab widget import")
    ]
    
    for code_snippet, desc in checks:
        if code_snippet in content:
            print(f"  [OK] {desc} found")
        else:
            print(f"  [FAIL] {desc} NOT found!")
    
except Exception as e:
    print(f"  [FAIL] Check failed: {e}")

# Check 4: Try to create SettingsDialog
print("\n[Check 4] Create SettingsDialog")
try:
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    
    from ui.main_window import SettingsDialog
    from config.config_manager import ConfigManager
    
    cm = ConfigManager()
    dialog = SettingsDialog(config=cm.config)
    
    print(f"  [OK] SettingsDialog created successfully")
    print(f"  Window title: {dialog.windowTitle()}")
    print(f"  Minimum width: {dialog.minimumWidth()}")
    
    # Check for tab widget
    tab_widget = None
    for child in dialog.children():
        if child.__class__.__name__ == 'QTabWidget':
            tab_widget = child
            break
    
    if tab_widget:
        print(f"  [OK] Tab widget found")
        print(f"  Number of tabs: {tab_widget.count()}")
        for i in range(tab_widget.count()):
            print(f"    Tab {i+1}: {tab_widget.tabText(i)}")
    else:
        print(f"  [FAIL] No tab widget found!")
    
    # Check for audio controls
    has_sample_rate = hasattr(dialog, 'sample_rate_combo')
    has_playback = hasattr(dialog, 'playback_blocksize_spin')
    has_record = hasattr(dialog, 'record_blocksize_spin')
    
    print(f"  Audio controls:")
    print(f"    sample_rate_combo: {'[OK]' if has_sample_rate else '[FAIL]'}")
    print(f"    playback_blocksize_spin: {'[OK]' if has_playback else '[FAIL]'}")
    print(f"    record_blocksize_spin: {'[OK]' if has_record else '[FAIL]'}")
    
except Exception as e:
    print(f"  [FAIL] Creation failed: {e}")
    import traceback
    traceback.print_exc()

# Check 5: Environment
print("\n[Check 5] Environment")
print(f"  Python version: {sys.version}")
try:
    from PyQt6.QtCore import QT_VERSION_STR, PYQT_VERSION_STR
    print(f"  Qt version: {QT_VERSION_STR}")
    print(f"  PyQt6 version: {PYQT_VERSION_STR}")
except:
    print(f"  [WARN] Cannot get Qt version info")

print("\n" + "="*70)
print("Diagnostic Complete!")
print("="*70)
print("\nPlease send this output to the developer if you found any issues.")

