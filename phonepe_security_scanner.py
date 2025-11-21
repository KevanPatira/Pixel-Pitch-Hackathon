#!/usr/bin/env python3
import os
import hashlib
import subprocess
import json
import psutil
import sqlite3
import logging
from datetime import datetime
from typing import List, Dict

class PhonePeSecurityScanner:
    def __init__(self):
        # Use a known test signature (you'll replace this later)
        self.genuine_phonepe_signature = "test_genuine_signature_12345"
        self.phonepe_package = "com.phonepe.app"
        self.suspicious_keywords = ["phonepe", "phonepay", "upi", "payment", "banking", "wallet", "pay"]
        self.overlay_indicators = ["overlay", "floating", "bubble", "hud", "float"]
        
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
        self.logger = logging.getLogger("PhonePeScanner")
        self.init_database()

    def init_database(self):
        self.conn = sqlite3.connect('security_scans.db', check_same_thread=False)
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS scan_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                app_name TEXT,
                package_name TEXT,
                signature_hash TEXT,
                is_suspicious BOOLEAN,
                threat_type TEXT,
                description TEXT
            )
        ''')
        self.conn.commit()

    def get_installed_apps(self) -> List[Dict]:
        """Simulate getting installed apps for demo"""
        demo_apps = [
            {
                'name': 'PhonePe',
                'package': 'com.phonepe.app',
                'signature': 'test_genuine_signature_12345',
                'type': 'genuine'
            },
            {
                'name': 'PhonePe Pro',
                'package': 'com.phonepro.payment',
                'signature': 'fake_signature_67890',
                'type': 'fake'
            },
            {
                'name': 'UPI Payment',
                'package': 'com.fake.upipayment',
                'signature': 'another_fake_signature',
                'type': 'fake'
            },
            {
                'name': 'WhatsApp',
                'package': 'com.whatsapp',
                'signature': 'whatsapp_sig',
                'type': 'normal'
            }
        ]
        return demo_apps

    def detect_fake_apps(self) -> List[Dict]:
        suspicious_apps = []
        installed_apps = self.get_installed_apps()
        
        print("🔍 Scanning applications...")
        for app in installed_apps:
            threats = self._analyze_app_threats(app)
            if threats:
                risk_level = self._calculate_risk_level(threats)
                suspicious_apps.append({
                    'app_info': app,
                    'threats': threats,
                    'risk_level': risk_level
                })
                self._log_suspicious_app(app, threats)
                print(f"   ⚠️  Found suspicious: {app['name']} - Risk: {risk_level}")
        
        return suspicious_apps

    def _analyze_app_threats(self, app: Dict) -> List[str]:
        threats = []
        app_name_lower = app['name'].lower()
        package_lower = app['package'].lower()
        
        # Check for suspicious names
        if any(keyword in app_name_lower or keyword in package_lower 
               for keyword in self.suspicious_keywords):
            if self.phonepe_package not in package_lower:
                threats.append("Suspicious naming pattern")
        
        # Check signature for PhonePe
        if 'phonepe' in app_name_lower or self.phonepe_package in package_lower:
            if app['signature'] != self.genuine_phonepe_signature:
                threats.append("Signature mismatch - Possible fake app")
        
        return threats

    def detect_overlay_attacks(self) -> List[Dict]:
        """Simulate overlay detection"""
        overlay_threats = []
        
        # Simulate finding overlay apps
        simulated_overlays = [
            {'process': 'com.floating.app', 'pid': 1234, 'threat': 'Floating overlay detected'},
            {'process': 'screen.overlay', 'pid': 5678, 'threat': 'Screen overlay application'}
        ]
        
        for process in psutil.process_iter(['name']):
            try:
                process_name = process.info['name'].lower()
                if any(indicator in process_name for indicator in self.overlay_indicators):
                    overlay_threats.append({
                        'process': process_name,
                        'pid': process.pid,
                        'threat': 'Potential overlay application'
                    })
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        
        # Add simulated threats for demo
        return overlay_threats + simulated_overlays

    def _calculate_risk_level(self, threats: List[str]) -> str:
        if any('Signature mismatch' in threat for threat in threats):
            return "CRITICAL"
        elif any('Suspicious naming' in threat for threat in threats):
            return "HIGH"
        return "MEDIUM"

    def _log_suspicious_app(self, app: Dict, threats: List[str]):
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT INTO scan_results 
            (timestamp, app_name, package_name, signature_hash, is_suspicious, threat_type, description)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            datetime.now().isoformat(),
            app['name'],
            app['package'],
            app.get('signature', 'N/A'),
            True,
            ' | '.join(threats),
            f"Potential fake app: {app['name']}"
        ))
        self.conn.commit()

    def generate_report(self, suspicious_apps: List[Dict], overlay_threats: List[Dict]):
        report = {
            'timestamp': datetime.now().isoformat(),
            'scan_summary': {
                'total_apps_scanned': len(self.get_installed_apps()),
                'suspicious_apps_found': len(suspicious_apps),
                'overlay_threats_found': len(overlay_threats)
            },
            'suspicious_apps': suspicious_apps,
            'overlay_threats': overlay_threats,
            'recommendations': self._generate_recommendations(suspicious_apps, overlay_threats)
        }
        
        with open('security_scan_report.json', 'w') as f:
            json.dump(report, f, indent=2)
        
        return report

    def _generate_recommendations(self, suspicious_apps, overlay_threats):
        recommendations = []
        if suspicious_apps:
            recommendations.extend([
                "🚨 IMMEDIATE ACTION: Uninstall suspicious applications",
                "✅ Only download PhonePe from official Google Play Store",
                "🔍 Verify app permissions before installation"
            ])
        if overlay_threats:
            recommendations.extend([
                "🛡️ Disable overlay permissions for unknown apps",
                "📱 Check 'Draw over other apps' in settings",
                "⚡ Install reputable anti-malware software"
            ])
        if not recommendations:
            recommendations.append("✅ System appears clean. Maintain regular scans.")
        
        return recommendations

def main():
    print("🚀 PhonePe Security Scanner - Hackathon Demo")
    print("=" * 50)
    
    scanner = PhonePeSecurityScanner()
    
    print("\n1. 🔍 Scanning for fake apps...")
    suspicious_apps = scanner.detect_fake_apps()
    
    print("\n2. 🛡️ Scanning for overlay attacks...")
    overlay_threats = scanner.detect_overlay_attacks()
    
    print("\n3. 📊 Generating report...")
    report = scanner.generate_report(suspicious_apps, overlay_threats)
    
    # Display results
    print("\n" + "=" * 50)
    print("📋 SCAN RESULTS SUMMARY:")
    print("=" * 50)
    print(f"📱 Total apps scanned: {report['scan_summary']['total_apps_scanned']}")
    print(f"❌ Suspicious apps found: {report['scan_summary']['suspicious_apps_found']}")
    print(f"⚠️  Overlay threats found: {report['scan_summary']['overlay_threats_found']}")
    
    if suspicious_apps:
        print("\n🔴 SUSPICIOUS APPS DETECTED:")
        for app in suspicious_apps:
            print(f"   🎯 App: {app['app_info']['name']}")
            print(f"      📦 Package: {app['app_info']['package']}")
            print(f"      📊 Risk Level: {app['risk_level']}")
            print(f"      🚨 Threats: {', '.join(app['threats'])}")
            print()
    
    if overlay_threats:
        print("\n🟡 OVERLAY THREATS DETECTED:")
        for threat in overlay_threats:
            print(f"   🔍 Process: {threat['process']} (PID: {threat['pid']})")
            print(f"      📝 Threat: {threat['threat']}")
            print()
    
    print("\n💡 SECURITY RECOMMENDATIONS:")
    for i, rec in enumerate(report['recommendations'], 1):
        print(f"   {i}. {rec}")
    
    print(f"\n📄 Full report saved to: security_scan_report.json")
    print("📊 Database file: security_scans.db")
    print("✅ Scan completed successfully!")

if __name__ == "__main__":
    main()