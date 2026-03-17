import subprocess
import platform
import re

def get_arp_table():
    try:
        print("Scanning ARP table...\n")
        result = subprocess.run(
            ['arp', '-a'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        output = result.stdout
        # Regex to find IP and MAC address pairs
        pattern = r'(\d+\.\d+\.\d+\.\d+)\s+([0-9a-fA-F:-]{17})'
        matches = re.findall(pattern, output)
        
        print(f"{'IP Address':<20} | {'MAC Address':<20}")
        print("-" * 45)
        
        entry_count = 0
        for ip, mac in matches:
            print(f"{ip:<20} | {mac:<20}")
            entry_count += 1
            
        print("-" * 45)
        print(f"Total entries: {entry_count}")
        
        save = input("\nSave results to file? (y/n): ").lower()
        if save == 'y':
            with open("arp_results.txt", "w") as f:
                f.write(f"{'IP Address':<20} | {'MAC Address':<20}\n")
                f.write("-" * 45 + "\n")
                for ip, mac in matches:
                    f.write(f"{ip:<20} | {mac:<20}\n")
                f.write("-" * 45 + "\n")
                f.write(f"Total entries: {entry_count}\n")
            print("Results saved to arp_results.txt")
            
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    print("=== ARP Scanner ===")
    get_arp_table()