import socket

# ================= UDP CONFIG =================
ESP32_IP = "192.168.0.150"   # 🔴 CHANGE to your ESP32 IP
ESP32_PORT = 4210

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)


def send_udp(lin, ang):
    """
    Send linear & angular velocity to ESP32
    """
    lin = int(max(min(lin, 255), -255))
    ang = int(max(min(ang, 255), -255))

    msg = f"{lin},{ang}"
    sock.sendto(msg.encode(), (ESP32_IP, ESP32_PORT))
