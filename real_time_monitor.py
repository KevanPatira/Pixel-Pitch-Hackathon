#!/usr/bin/env python3
import time
import threading
from datetime import datetime

class RealTimeMonitor:
    def __init__(self, scanner):
        self.scanner = scanner
        self.monitoring = False
        
    def start_monitoring(self):
        """Start real-time monitoring"""
        self.monitoring = True
        print("🔄 Starting real-time monitoring...")
        print("   Monitoring for fake apps and overlay attacks...")
        print("   Press Ctrl+C to stop monitoring\n")
        
        # Start monitoring thread
        monitor_thread = threading.Thread(target=self._monitor_loop)
        monitor_thread.daemon = True
        monitor_thread.start()
        
    def stop_monitoring(self):
        """Stop real-time monitoring"""
        self.monitoring = False
        print("\n🛑 Monitoring stopped")
        
    def _monitor_loop(self):
        """Main monitoring loop"""
        alert_count = 0
        
        while self.monitoring:
            try:
                # Check for fake apps
                suspicious_apps = self.scanner.detect_fake_apps()
                if suspicious_apps:
                    alert_count += 1
                    timestamp = datetime.now().strftime("%H:%M:%S")
                    print(f"🚨 [{timestamp}] ALERT #{alert_count}: {len(suspicious_apps)} suspicious app(s) detected!")
                    for app in suspicious_apps:
                        print(f"      ⚠️  {app['app_info']['name']} - {app['risk_level']} risk")
                
                # Check for overlays
                overlay_threats = self.scanner.detect_overlay_attacks()
                if overlay_threats:
                    alert_count += 1
                    timestamp = datetime.now().strftime("%H:%M:%S")
                    print(f"🚨 [{timestamp}] ALERT #{alert_count}: {len(overlay_threats)} overlay threat(s) detected!")
                    for threat in overlay_threats:
                        print(f"      ⚠️  {threat['process']} - {threat['threat']}")
                
                time.sleep(10)  # Check every 10 seconds
                
            except Exception as e:
                print(f"Monitoring error: {e}")
                time.sleep(5)

def main():
    from phonepe_security_scanner import PhonePeSecurityScanner
    
    scanner = PhonePeSecurityScanner()
    monitor = RealTimeMonitor(scanner)
    
    try:
        monitor.start_monitoring()
        # Keep main thread alive
        while monitor.monitoring:
            time.sleep(1)
    except KeyboardInterrupt:
        monitor.stop_monitoring()

if __name__ == "__main__":
    main()