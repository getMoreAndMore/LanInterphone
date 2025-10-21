"""
音频设备测试脚本
用于检查麦克风和扬声器是否正常工作
"""
import sounddevice as sd
import numpy as np
import sys


def test_devices():
    """测试音频设备"""
    print("=" * 60)
    print("音频设备列表")
    print("=" * 60)
    print(sd.query_devices())
    print()


def test_microphone():
    """测试麦克风"""
    print("=" * 60)
    print("麦克风测试")
    print("=" * 60)
    
    try:
        duration = 3  # 录音时长（秒）
        sample_rate = 16000
        
        print(f"开始录音 {duration} 秒，请对着麦克风说话...")
        recording = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype='int16'
        )
        sd.wait()
        print("录音完成！")
        
        print("播放录音...")
        sd.play(recording, sample_rate)
        sd.wait()
        print("播放完成！")
        
        # 检查音量
        max_amplitude = np.max(np.abs(recording))
        print(f"\n录音音量: {max_amplitude} / 32767")
        
        if max_amplitude < 1000:
            print("⚠️ 警告: 录音音量过低，请检查麦克风设置")
        elif max_amplitude > 30000:
            print("⚠️ 警告: 录音音量过高，可能产生失真")
        else:
            print("✅ 麦克风工作正常")
        
        return True
    except Exception as e:
        print(f"❌ 麦克风测试失败: {e}")
        return False


def test_speaker():
    """测试扬声器"""
    print("\n" + "=" * 60)
    print("扬声器测试")
    print("=" * 60)
    
    try:
        duration = 1  # 秒
        frequency = 440  # Hz (A4音符)
        sample_rate = 16000
        
        print(f"播放 {frequency}Hz 测试音...")
        
        # 生成正弦波
        t = np.linspace(0, duration, int(sample_rate * duration))
        audio = np.sin(2 * np.pi * frequency * t) * 0.3  # 降低音量
        audio = (audio * 32767).astype('int16')
        
        sd.play(audio, sample_rate)
        sd.wait()
        
        print("✅ 如果听到了声音，扬声器工作正常")
        return True
    except Exception as e:
        print(f"❌ 扬声器测试失败: {e}")
        return False


def test_latency():
    """测试音频延迟"""
    print("\n" + "=" * 60)
    print("音频延迟测试")
    print("=" * 60)
    
    try:
        # 查询默认设备的延迟
        default_input = sd.query_devices(kind='input')
        default_output = sd.query_devices(kind='output')
        
        print(f"输入设备延迟: {default_input['default_low_input_latency']*1000:.1f} ms")
        print(f"输出设备延迟: {default_output['default_low_output_latency']*1000:.1f} ms")
        
        total_latency = (default_input['default_low_input_latency'] + 
                        default_output['default_low_output_latency']) * 1000
        print(f"总延迟: {total_latency:.1f} ms")
        
        if total_latency < 50:
            print("✅ 延迟很低，适合实时对讲")
        elif total_latency < 100:
            print("⚠️ 延迟一般，基本可用")
        else:
            print("❌ 延迟较高，可能影响使用体验")
        
        return True
    except Exception as e:
        print(f"延迟测试失败: {e}")
        return False


def main():
    """主函数"""
    print("\n🎙️ LAN对讲机 - 音频设备测试\n")
    
    # 测试设备列表
    test_devices()
    
    # 测试麦克风
    mic_ok = test_microphone()
    
    # 测试扬声器
    speaker_ok = test_speaker()
    
    # 测试延迟
    test_latency()
    
    # 总结
    print("\n" + "=" * 60)
    print("测试总结")
    print("=" * 60)
    
    if mic_ok and speaker_ok:
        print("✅ 所有测试通过，可以正常使用对讲机！")
    else:
        print("❌ 部分测试失败，请检查音频设备设置")
        print("\n建议：")
        print("1. 检查麦克风和扬声器是否正确连接")
        print("2. 在Windows设置中检查音频设备")
        print("3. 更新音频驱动程序")
        print("4. 尝试重启电脑")
    
    print("=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n测试已取消")
    except Exception as e:
        print(f"\n测试出错: {e}")
    finally:
        input("\n按回车键退出...")

