#!/usr/bin/env python3
"""
API Management Script for CodeGenius
Simple command-line interface to manage API keys
"""

import sys
import argparse
from config import config, get_api_key, set_api_key, is_api_enabled

def print_status():
    """Print current API status"""
    print("🔧 CodeGenius API Configuration Status")
    print("=" * 50)
    print("Default Provider: Groq")
    print("-" * 50)
    
    apis = config.list_available_apis()
    if not apis:
        print("❌ No APIs configured")
        return
    
    for provider, enabled in apis.items():
        status = "✅ Enabled" if enabled else "❌ Disabled"
        print(f"{provider.upper()}: {status}")
    
    print(f"\n📊 Total APIs: {len(apis)}")
    print(f"✅ Enabled: {sum(1 for enabled in apis.values() if enabled)}")
    print(f"❌ Disabled: {sum(1 for enabled in apis.values() if not enabled)}")

def set_api(provider, api_key):
    """Set API key for a provider"""
    if set_api_key(provider, api_key):
        print(f"✅ {provider.upper()} API key set successfully")
    else:
        print(f"❌ Failed to set {provider.upper()} API key")

def get_api(provider):
    """Get API key for a provider (masked)"""
    api_key = get_api_key(provider)
    if api_key:
        # Show only first and last 4 characters
        masked_key = api_key[:4] + "*" * (len(api_key) - 8) + api_key[-4:]
        print(f"✅ {provider.upper()} API key: {masked_key}")
    else:
        print(f"❌ No API key found for {provider.upper()}")

def test_api(provider):
    """Test if API is working"""
    if is_api_enabled(provider):
        print(f"✅ {provider.upper()} API is enabled and configured")
    else:
        print(f"❌ {provider.upper()} API is not configured or disabled")

def interactive_setup():
    """Interactive setup for API keys"""
    print("🔧 Interactive API Setup")
    print("=" * 30)
    
    providers = ["groq", "gemini", "huggingface"]
    
    for provider in providers:
        print(f"\n📝 Setting up {provider.upper()} API:")
        api_key = input(f"Enter your {provider.upper()} API key (or press Enter to skip): ").strip()
        
        if api_key:
            if set_api_key(provider, api_key):
                print(f"✅ {provider.upper()} configured successfully")
            else:
                print(f"❌ Failed to configure {provider.upper()}")
        else:
            print(f"⚠️ Skipped {provider.upper()}")
    
    print("\n🎉 Setup complete!")
    print_status()

def main():
    parser = argparse.ArgumentParser(description="Manage CodeGenius API configuration")
    parser.add_argument("command", choices=["status", "set", "get", "test", "setup"], 
                       help="Command to execute")
    parser.add_argument("--provider", "-p", choices=["groq", "gemini", "huggingface"],
                       help="API provider")
    parser.add_argument("--key", "-k", help="API key value")
    
    args = parser.parse_args()
    
    if args.command == "status":
        print_status()
    
    elif args.command == "set":
        if not args.provider or not args.key:
            print("❌ Both --provider and --key are required for 'set' command")
            sys.exit(1)
        set_api(args.provider, args.key)
    
    elif args.command == "get":
        if not args.provider:
            print("❌ --provider is required for 'get' command")
            sys.exit(1)
        get_api(args.provider)
    
    elif args.command == "test":
        if not args.provider:
            print("❌ --provider is required for 'test' command")
            sys.exit(1)
        test_api(args.provider)
    
    elif args.command == "setup":
        interactive_setup()

if __name__ == "__main__":
    main() 