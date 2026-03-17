import subprocess
import platform
import re

def ping_host(host):
    os_type = platform.system().lower()
    param = '-n' if os_type == 'windows' else '-c'
    
    try:
        print(f"Pinging {host}...")
        result = subprocess.run(
            ['ping', param, '4', host],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=10
        )
        
        output = result.stdout
        
        # Check reachability
        if result.returncode == 0:
            print(f"Status: Reachable")
            
            # Extract average time using regex
            if os_type == 'windows':
                time_match = re.search(r'Average = (\d+ms)', output)
            else:
                time_match = re.search(r'mdev = [\d\.]+/([\d\.]+)/', output)
                
            if time_match:
                avg_time = time_match.group(1) if os_type == 'windows' else f"{time_match.group(1)}ms"
                print(f"Average Time: {avg_time}")
            else:
                print("Average Time: Could not extract")
        else:
            print(f"Status: Unreachable")
            
    except subprocess.TimeoutExpired:
        print("Error: The ping command timed out.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    print("=== Ping Scanner ===")
    multi = input("Ping multiple hosts? (y/n): ").lower()
    
    if multi == 'y':
        hosts = input("Enter hostnames or IPs separated by space: ").split()
        for h in hosts:
            print("-" * 20)
            ping_host(h)
    else:
        host = input("Enter hostname or IP: ")
        ping_host(host)