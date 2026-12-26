"""Factory flash only. Prefer the web OTA for compatible V4 installations."""
import hashlib
import subprocess
import sys
from pathlib import Path
from serial.tools.list_ports import comports

def main():
    folder = Path(__file__).resolve().parent / "firmware"
    image = folder / "WatchLink-S3-4.0.1-Factory.bin"
    expected = dict(line.split()[::-1] for line in (folder / "SHA256SUMS").read_text().splitlines())
    if hashlib.sha256(image.read_bytes()).hexdigest() != expected[image.name]:
        sys.exit("固件校验失败，停止烧录")
    ports = list(comports())
    if not ports:
        sys.exit("未发现串口，请检查 USB 数据线")
    for i, p in enumerate(ports,1):
        print(i, p.device, p.description)
    idx = input("选择列表序号 > ").strip()
    if idx not in map(str, range(1,len(ports)+1)):
        sys.exit("未选择有效端口")
    port = ports[int(idx)-1].device
    print(port, "仅适用于 ESP32-S3 N16R8，覆盖引导、分区表、配置和应用。")
    if input("确认已备份并输入 YES > ") != "YES":
        sys.exit("已取消")
    subprocess.run([sys.executable,"-m","esptool","--chip","esp32s3","--port",port,
                    "--baud","460800","write_flash","0x0",str(image)],check=True)
    print("烧录完成。松开 BOOT 并按 RST，再用 GUI 读取热点密码。")

if __name__ == "__main__":
    main()
