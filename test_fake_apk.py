#!/usr/bin/env python3
"""
Test script to simulate fake APK detection
"""

def create_test_scenarios():
    """Create different test scenarios for fake APKs"""
    
    test_cases = [
        {
            "name": "Exact Name Clone",
            "app_name": "PhonePe",
            "package": "com.phonepe.fake",
            "signature": "fake_signature_1",
            "expected_detection": "Signature mismatch"
        },
        {
            "name": "Similar Name",
            "app_name": "PhonePe Pro",
            "package": "com.phonepay.pro",
            "signature": "fake_signature_2", 
            "expected_detection": "Suspicious naming"
        },
        {
            "name": "UPI Fake",
            "app_name": "UPI Payments",
            "package": "com.upi.payments.fake",
            "signature": "fake_signature_3",
            "expected_detection": "Suspicious naming"
        },
        {
            "name": "Genuine PhonePe",
            "app_name": "PhonePe",
            "package": "com.phonepe.app",
            "signature": "test_genuine_signature_12345",
            "expected_detection": "None"
        }
    ]
    
    return test_cases

def run_detection_tests():
    """Run all test cases"""
    from phonepe_security_scanner import PhonePeSecurityScanner
    
    scanner = PhonePeSecurityScanner()
    test_cases = create_test_scenarios()
    
    print("🧪 RUNNING FAKE APK DETECTION TESTS")
    print("=" * 50)
    
    passed = 0
    failed = 0
    
    for i, test in enumerate(test_cases, 1):
        print(f"\nTest {i}: {test['name']}")
        print(f"   App: {test['app_name']}")
        print(f"   Package: {test['package']}")
        
        # Create app dict for scanner
        app_info = {
            'name': test['app_name'],
            'package': test['package'],
            'signature': test['signature'],
            'type': 'test'
        }
        
        # Run detection
        threats = scanner._analyze_app_threats(app_info)
        
        if threats:
            detection_result = ", ".join(threats)
            print(f"   ✅ DETECTED: {detection_result}")
        else:
            detection_result = "None"
            print(f"   ✅ CLEAN: No threats detected")
        
        # Verify expected result
        if test['expected_detection'] in detection_result:
            print(f"   🎯 EXPECTED: {test['expected_detection']} - MATCH")
            passed += 1
        else:
            print(f"   ❌ EXPECTED: {test['expected_detection']} - NO MATCH")
            failed += 1
    
    print("\n" + "=" * 50)
    print(f"📊 TEST RESULTS: {passed} passed, {failed} failed")
    print("✅ Fake APK detection is working!" if passed == len(test_cases) else "❌ Some tests failed")

if __name__ == "__main__":
    run_detection_tests()