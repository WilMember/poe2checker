import subprocess
import time
import platform
import threading
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

# Ваш список данных
RAW_DATA = """
par.speedtest.pathofexile.com
zaf-m.speedtest.pathofexile.com
zaf.speedtest.pathofexile.com
us.speedtest.pathofexile.com
dal.speedtest.pathofexile.com
mil.speedtest.pathofexile.com
sg.speedtest.pathofexile.com
sng.speedtest.pathofexile.com
eu.speedtest.pathofexile.com
ams.speedtest.pathofexile.com
nz.speedtest.pathofexile.com
wdc.speedtest.pathofexile.com
hkg.speedtest.pathofexile.com
sto.speedtest.pathofexile.com
au.speedtest.pathofexile.com
mo.speedtest.pathofexile.com
mos.speedtest.pathofexile.com
br.speedtest.pathofexile.com
fra.speedtest.pathofexile.com
sjc.speedtest.pathofexile.com
lon.speedtest.pathofexile.com
jp.speedtest.pathofexile.com
tor.speedtest.pathofexile.com
"""

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    CYAN = '\033[96m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def parse_targets(data):
    targets = []
    for line in data.strip().split('\n'):
        parts = line.split()
        for p in parts:
            targets.append(p.strip())
    
    unique_targets = []
    for t in targets:
        if t not in unique_targets and t:
            unique_targets.append(t)
    return unique_targets

def ping_host(host):
    result = {
        "host": host,
        "status": "OFFLINE",
        "latency": "---",
        "color": Colors.RED,
        "info": "Unreachable"
    }

    # Используем -n 1 для одного пакета и -w 1000 для таймаута
    command = ['ping', '-n', '1', '-w', '1000', host]

    try:
        start_time = time.perf_counter()
        
        # ГЛАВНОЕ ИЗМЕНЕНИЕ: Мы убрали text=True. 
        # Теперь subprocess возвращает байты, и мы не получаем UnicodeDecodeError.
        # Мы просто смотрим на код возврата (returncode).
        process = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=2)
        
        end_time = time.perf_counter()

        if process.returncode == 0:
            latency = (end_time - start_time) * 1000
            result["status"] = "ONLINE"
            result["latency"] = f"{latency:.0f}ms"
            result["color"] = Colors.GREEN
            result["info"] = "ICMP OK"
        else:
            result["info"] = "No Response"

    except subprocess.TimeoutExpired:
        result["info"] = "Timeout"
    except Exception as e:
        # На всякий случай ловим ошибки, но уже без проблем с кодировкой
        result["info"] = "Error"

    return result

def main():
    targets = parse_targets(RAW_DATA)
    
    print(f"{Colors.BOLD}{Colors.CYAN}=== PoE 2 ICMP (Ping) Monitor  ==={Colors.RESET}")
    print(f"Total targets: {len(targets)}")
    print("-" * 75)

    while True:
        print(f"{Colors.BOLD}Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{Colors.RESET}")
        print(f"{'HOST':<35} | {'STATUS':<7} | {'LATENCY':<8} | {'INFO'}")
        print("-" * 75)

        with ThreadPoolExecutor(max_workers=10) as executor:
            results = list(executor.map(ping_host, targets))

        for res in results:
            status_color = res['color']
            status_str = f"{status_color}{res['status']}{Colors.RESET}"
            latency_str = f"{status_color}{res['latency']}{Colors.RESET}"
            print(f"{res['host']:<35} | {status_str:<16} | {latency_str:<17} | {res['info']}")

        print("-" * 75)
        print(f"\n{Colors.YELLOW}Waiting 30 seconds for next check... (Ctrl+C to stop){Colors.RESET}\n")
        time.sleep(30)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")
