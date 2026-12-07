import platform
import sys

try:
    import psutil
except ImportError:
    print("The required package 'psutil' is not installed.")
    print("Install it with: python -m pip install psutil")
    sys.exit(1)


def detect_hardware():
    print("Hardware Detection Results:")
    print("---------------------------")
    print(f"CPU: {platform.processor() or platform.machine() or 'Unknown'}")
    print(f"CPU Cores: {psutil.cpu_count(logical=False) or 'Unknown'}")
    print(f"CPU Threads: {psutil.cpu_count(logical=True) or 'Unknown'}")
    memory_gb = psutil.virtual_memory().total / (1024 ** 3)
    print(f"RAM: {memory_gb:.2f} GB")
    print(f"Operating System: {platform.system()} {platform.release()}")


if __name__ == "__main__":
    detect_hardware()
