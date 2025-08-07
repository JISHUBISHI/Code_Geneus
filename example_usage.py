#!/usr/bin/env python3
"""
Example Usage of Centralized API Configuration
Shows how to use the config system in your own code
"""

from config import config, get_api_key, set_api_key, is_api_enabled

def example_basic_usage():
    """Example of basic API configuration usage"""
    print("🔧 Example: Basic API Configuration Usage")
    print("=" * 50)
    
    # Check if Groq API is enabled
    if is_api_enabled("groq"):
        print("✅ Groq API is enabled")
        
        # Get the API key
        api_key = get_api_key("groq")
        print(f"🔑 API Key: {api_key[:8]}...{api_key[-4:]}")
        
        # Use the API key in your code
        print("🚀 Ready to use Groq API!")
    else:
        print("❌ Groq API is not configured")
        print("💡 Set it up with: python manage_apis.py set --provider groq --key 'your-key'")

def example_advanced_usage():
    """Example of advanced configuration usage"""
    print("\n🔧 Example: Advanced Configuration Usage")
    print("=" * 50)
    
    # Get full configuration for a provider
    groq_config = config.get_api_config("groq")
    print(f"📋 Groq Configuration:")
    print(f"   Model: {groq_config.get('model', 'Not set')}")
    print(f"   Temperature: {groq_config.get('temperature', 'Not set')}")
    print(f"   Max Tokens: {groq_config.get('max_tokens', 'Not set')}")
    print(f"   Enabled: {groq_config.get('enabled', False)}")
    
    # Get application settings
    debug_mode = config.get_app_setting("debug", False)
    port = config.get_app_setting("port", 5000)
    print(f"\n⚙️ App Settings:")
    print(f"   Debug Mode: {debug_mode}")
    print(f"   Port: {port}")
    
    # Get AI settings
    default_provider = config.get_ai_setting("default_provider", "groq")
    fallback_enabled = config.get_ai_setting("fallback_enabled", True)
    print(f"\n🤖 AI Settings:")
    print(f"   Default Provider: {default_provider}")
    print(f"   Fallback Enabled: {fallback_enabled}")

def example_validation():
    """Example of configuration validation"""
    print("\n🔧 Example: Configuration Validation")
    print("=" * 50)
    
    # Validate the current configuration
    validation = config.validate_config()
    
    print(f"✅ Valid: {validation['valid']}")
    print(f"📊 Available APIs: {validation['available_apis']}")
    
    if validation['errors']:
        print(f"❌ Errors: {validation['errors']}")
    
    if validation['warnings']:
        print(f"⚠️ Warnings: {validation['warnings']}")

def example_export_import():
    """Example of exporting and importing configuration"""
    print("\n🔧 Example: Export/Import Configuration")
    print("=" * 50)
    
    # Export configuration (safe - without API keys)
    safe_config = config.export_config(include_keys=False)
    print("📤 Exported configuration (safe):")
    print(f"   APIs configured: {list(safe_config.get('apis', {}).keys())}")
    print(f"   App settings: {list(safe_config.get('app_settings', {}).keys())}")
    print(f"   AI settings: {list(safe_config.get('ai_settings', {}).keys())}")

def example_environment_variables():
    """Example of environment variable priority"""
    print("\n🔧 Example: Environment Variable Priority")
    print("=" * 50)
    
    import os
    
    # Check if environment variable is set
    env_key = os.getenv("GROQ_API_KEY")
    if env_key:
        print(f"✅ GROQ_API_KEY environment variable is set: {env_key[:8]}...{env_key[-4:]}")
        print("💡 Environment variables take priority over config file")
    else:
        print("❌ GROQ_API_KEY environment variable is not set")
        print("💡 You can set it with: export GROQ_API_KEY='your-key'")

def example_multiple_providers():
    """Example of working with multiple API providers"""
    print("\n🔧 Example: Multiple API Providers")
    print("=" * 50)
    
    providers = ["groq", "openai", "anthropic", "huggingface"]
    
    print("📊 Checking all providers:")
    for provider in providers:
        if is_api_enabled(provider):
            print(f"   ✅ {provider.upper()}: Enabled")
        else:
            print(f"   ❌ {provider.upper()}: Disabled")
    
    # Find the first available provider
    available_providers = [p for p in providers if is_api_enabled(p)]
    if available_providers:
        print(f"\n🎯 First available provider: {available_providers[0].upper()}")
    else:
        print("\n❌ No API providers are configured")

def main():
    """Run all examples"""
    print("🚀 CodeGenius API Configuration Examples")
    print("=" * 60)
    
    example_basic_usage()
    example_advanced_usage()
    example_validation()
    example_export_import()
    example_environment_variables()
    example_multiple_providers()
    
    print("\n" + "=" * 60)
    print("🎉 Examples completed!")
    print("\n💡 Next steps:")
    print("   1. Set up your API keys: python manage_apis.py setup")
    print("   2. Check status: python manage_apis.py status")
    print("   3. Run the Flask app: python app_with_ai.py")

if __name__ == "__main__":
    main() 