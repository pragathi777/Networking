import subprocess
import shutil

def check_nmap():
    if shutil.which("nmap") is None:
        print("Error: Nmap is not installed or not in system PATH.")
        return False
    print("Nmap is installed.")
    return True

def run_nmap_scan(target, scan_type):
    scan_args = {
        '1': ['nmap', '-sn', target],
        '2': ['nmap', target],
        '3': ['nmap', '-sV', target]
    }
    
    cmd = scan_args.get(scan_type)
    if not cmd:
        print("Invalid choice.")
        return
        
    try:
        print("Scanning... (this may take a while)")
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=120
        )
        
        if result.returncode == 0:
            print("Scan completed successfully.\nResults:")
            print("=" * 40)
            print(result.stdout)
            print("=" * 40)
            
            save = input("Save results to file? (y/n): ").lower()
            if save == 'y':
                with open("nmap_results.txt", "w") as f:
                    f.write(result.stdout)
                print("Results saved to nmap_results.txt")
        else:
            print("Error during scan:")
            print(result.stderr)
            
    except subprocess.TimeoutExpired:
        print("Error: Scan timed out.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    print("=== Nmap Scanner ===")
    if check_nmap():
        target = input("Enter target IP or network (e.g., 192.168.1.1): ")
        print("Select scan type:")
        print("1. Basic Host Discovery (-sn)")
        print("2. Port Scan (1-1000)")
        print("3. Service Version Detection (-sV)")
        
        choice = input("Enter choice (1-3): ")
        run_nmap_scan(target, choice)