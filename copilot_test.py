import os
import platform
import subprocess

def get_uptime():
    try:
        if platform.system() == "Windows":
            import ctypes
            uptime_ms = ctypes.windll.kernel32.GetTickCount64()
            uptime_sec = int(uptime_ms // 1000)
        elif platform.system() == "Linux":
            with open('/proc/uptime', 'r') as f:
                uptime_sec = int(float(f.readline().split()[0]))
        elif platform.system() == "Darwin":  # macOS
            # Use sysctl for uptime on macOS
            result = subprocess.run([
                'sysctl', '-n', 'kern.boottime'
            ], capture_output=True, text=True, check=True)
            import re, time
            match = re.search(r'sec = (\\d+),', result.stdout)
            if not match:
                return -1
            boot_time = int(match.group(1))
            uptime_sec = int(time.time() - boot_time)
        else:
            return -1
        return uptime_sec
    except subprocess.CalledProcessError:
        print("Error retrieving uptime: Command failed.")
        return -1
    except Exception as e:
        print(f"Error retrieving uptime: {e}")
        return -1


def format_uptime(uptime_sec):
    days = uptime_sec // (24 * 3600)
    hours = (uptime_sec % (24 * 3600)) // 3600
    minutes = (uptime_sec % 3600) // 60
    seconds = uptime_sec % 60
    return f"{days}d {hours}h {minutes}m {seconds}s"


def main():
    uptime_sec = get_uptime()
    if uptime_sec == -1:
        print("Could not determine system uptime.")
    else:
        print("System uptime:", format_uptime(uptime_sec))


if __name__ == "__main__":
    main()