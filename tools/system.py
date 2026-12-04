
import os
import psutil


def get_system_status():
    """PCの現在の状態を取得する"""

    battery = psutil.sensors_battery()

    return {
        "cpu_percent": psutil.cpu_percent(interval=0.5),
        "cpu_count": os.cpu_count(),
        "memory_percent": psutil.virtual_memory().percent,
        "disk_percent": psutil.disk_usage("/").percent,
        "battery_percent": (
            battery.percent if battery is not None else None
        )
    }


def format_system_status():
    """PCの状態を読みやすい文章に変換する"""

    status = get_system_status()

    lines = [
        "=== System Status ===",
        f"CPU使用率: {status['cpu_percent']}%",
        f"論理CPU数: {status['cpu_count']}",
        f"メモリ使用率: {status['memory_percent']}%",
        f"ディスク使用率: {status['disk_percent']}%"
    ]

    if status["battery_percent"] is not None:
        lines.append(
            f"バッテリー残量: {status['battery_percent']}%"
        )
    else:
        lines.append("バッテリー: なし・取得不可")

    return "\n".join(lines)
