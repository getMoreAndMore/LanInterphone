"""
网络连接测试脚本
用于检查网络配置和连通性
"""
import socket
import sys


def get_local_ip():
    """获取本机IP"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "无法获取"


def test_port(port=9527):
    """测试端口是否可用"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind(("0.0.0.0", port))
        sock.close()
        return True
    except Exception as e:
        return False


def test_connection(target_ip, port=9527):
    """测试到目标IP的连接"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(2)
        
        # 发送测试数据
        test_data = b"PING"
        sock.sendto(test_data, (target_ip, port))
        
        print(f"✅ 成功发送测试数据到 {target_ip}:{port}")
        sock.close()
        return True
    except Exception as e:
        print(f"❌ 连接失败: {e}")
        return False


def main():
    """主函数"""
    print("\n" + "=" * 60)
    print("🌐 LAN对讲机 - 网络测试")
    print("=" * 60)
    
    # 获取本机IP
    local_ip = get_local_ip()
    print(f"\n📍 本机IP地址: {local_ip}")
    
    if local_ip == "无法获取":
        print("❌ 无法获取本机IP，请检查网络连接")
        return
    
    # 测试端口
    print("\n" + "-" * 60)
    print("测试端口可用性")
    print("-" * 60)
    
    port = 9527
    if test_port(port):
        print(f"✅ 端口 {port} 可用")
    else:
        print(f"❌ 端口 {port} 被占用或无法绑定")
        print(f"   建议：在程序设置中更换端口号")
    
    # 测试连接（可选）
    print("\n" + "-" * 60)
    print("测试连接到其他设备（可选）")
    print("-" * 60)
    
    target = input("输入目标IP地址（直接回车跳过）: ").strip()
    
    if target:
        print(f"\n正在测试连接到 {target}...")
        test_connection(target, port)
    else:
        print("跳过连接测试")
    
    # 网络信息
    print("\n" + "-" * 60)
    print("网络信息")
    print("-" * 60)
    
    try:
        hostname = socket.gethostname()
        print(f"主机名: {hostname}")
        
        # 获取所有IP地址
        all_ips = socket.gethostbyname_ex(hostname)[2]
        print(f"所有IP地址: {', '.join(all_ips)}")
    except Exception as e:
        print(f"获取网络信息失败: {e}")
    
    # 总结
    print("\n" + "=" * 60)
    print("使用提示")
    print("=" * 60)
    print(f"✓ 创建房间时，告诉其他人你的IP: {local_ip}")
    print(f"✓ 加入房间时，输入房主的IP地址")
    print(f"✓ 确保所有设备连接到同一WiFi或局域网")
    print(f"✓ 防火墙可能需要允许端口 {port}")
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

