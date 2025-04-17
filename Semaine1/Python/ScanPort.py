import socket
import json
import concurrent.futures
from datetime import datetime

class PortScanner:
    def __init__(self):
        self.common_ports = {
            # Ports courants et leurs services associés
            20: "FTP (Data)",
            21: "FTP (Control)",
            22: "SSH",
            23: "Telnet",
            25: "SMTP",
            53: "DNS",
            80: "HTTP",
            110: "POP3",
            143: "IMAP",
            443: "HTTPS",
            465: "SMTPS",
            587: "SMTP (Submission)",
            993: "IMAPS",
            995: "POP3S",
            3306: "MySQL",
            3389: "RDP",
            5432: "PostgreSQL",
            8080: "HTTP Proxy"
        }
        
    def scan_port(self, target, port, timeout=1):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(timeout)
                result = s.connect_ex((target, port))
                if result == 0:
                    service = self.common_ports.get(port, "Unknown service")
                    return port, service, "open"
                else:
                    return port, None, "closed"
        except (socket.timeout, socket.error):
            return port, None, "filtered"
        except Exception as e:
            return port, None, f"error: {str(e)}"

    def scan_range(self, target, start_port, end_port, max_threads=100):
        open_ports = []
        start_time = datetime.now()
        
        print(f"\nScanning target {target} from port {start_port} to {end_port}")
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=max_threads) as executor:
            futures = [executor.submit(self.scan_port, target, port) for port in range(start_port, end_port + 1)]
            
            for future in concurrent.futures.as_completed(futures):
                port, service, status = future.result()
                if status == "open":
                    print(f"Port {port} ({service}) is {status}")
                    open_ports.append({"port": port, "service": service, "status": status})
                elif status.startswith("error"):
                    print(f"Port {port}: {status}")
        
        end_time = datetime.now()
        scan_duration = end_time - start_time
        
        results = {
            "target": target,
            "start_port": start_port,
            "end_port": end_port,
            "scan_start": str(start_time),
            "scan_end": str(end_time),
            "scan_duration": str(scan_duration),
            "open_ports": open_ports
        }
        
        return results

    def export_to_json(self, data, filename):
        with open(filename, 'w') as f:
            json.dump(data, f, indent=4)
        print(f"\nResults exported to {filename}")

def main():
    print("=== Python Port Scanner ===")
    scanner = PortScanner()
    
    target = input("Enter target IP or hostname: ")
    start_port = int(input("Enter start port: "))
    end_port = int(input("Enter end port: "))
    
    results = scanner.scan_range(target, start_port, end_port)
    
    export = input("\nExport results to JSON? (y/n): ").lower()
    if export == 'y':
        filename = input("Enter filename (e.g., scan_results.json): ")
        scanner.export_to_json(results, filename)
    
    print("\nScan completed!")

if __name__ == "__main__":
    main()