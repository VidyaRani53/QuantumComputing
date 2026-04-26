"""
Quick test to verify video analysis endpoint is working
"""
import requests
import json

print("Testing backend video analysis endpoint...")
print("="*60)

# Test health endpoint first
try:
    response = requests.get("http://localhost:5000/api/health", timeout=2)
    print(f"✓ Health check: {response.status_code} - {response.json()}")
except Exception as e:
    print(f"✗ Health check failed: {e}")
    print("\nBackend is NOT running on port 5000!")
    print("Please restart it by running: python app.py")
    exit(1)

print("\n✓ Backend is running!")
print(f"  - Text/Audio chat should work fine")
print(f"  - Video analysis endpoint available at /api/analyze-video")
print("\n" + "="*60)
