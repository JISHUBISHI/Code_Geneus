"""
Configuration file for CodeGenius
Centralized storage for all API keys and configuration settings
"""

import os
import json
from pathlib import Path
from typing import Dict, Any, Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class APIConfig:
    """Centralized API configuration management"""
    
    def __init__(self, config_file: str = "api_keys.json"):
        """
        Initialize API configuration
        
        Args:
            config_file (str): Path to the JSON file storing API keys
        """
        self.config_file = Path(config_file)
        self.config = self._load_config()
        
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file or create default"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    config = json.load(f)
                logger.info(f"✅ Loaded configuration from {self.config_file}")
                return config
            except (json.JSONDecodeError, FileNotFoundError) as e:
                logger.warning(f"⚠️ Could not load config file: {e}")
                return self._create_default_config()
        else:
            logger.info(f"📝 Creating new configuration file: {self.config_file}")
            return self._create_default_config()
    
    def _create_default_config(self) -> Dict[str, Any]:
        """Create default configuration structure"""
        default_config = {
            "apis": {
                "groq": {
                    "api_key": "",
                    "enabled": False,
                    "model": "llama3-70b-8192",
                    "temperature": 0.1,
                    "max_tokens": 8192
                },
                "gemini": {
                    "api_key": "",
                    "enabled": False,
                    "model": "gemini-pro",
                    "temperature": 0.1,
                    "max_tokens": 8192
                },

                "huggingface": {
                    "api_key": "",
                    "enabled": False,
                    "model": "meta-llama/Llama-2-70b-chat-hf",
                    "temperature": 0.1,
                    "max_tokens": 4096
                }
            },
            "app_settings": {
                "debug": True,
                "host": "0.0.0.0",
                "port": 5000,
                "secret_key": "your-secret-key-here",
                "max_upload_size": 16777216  # 16MB
            },
                "ai_settings": {
        "default_provider": "groq",
                "fallback_enabled": True,
                "cache_enabled": True,
                "cache_duration": 3600,  # 1 hour
                "rate_limit": {
                    "requests_per_minute": 60,
                    "requests_per_hour": 1000
                }
            },
            "logging": {
                "level": "INFO",
                "file": "codegenius.log",
                "max_size": 10485760,  # 10MB
                "backup_count": 5
            }
        }
        
        # Save default config
        self._save_config(default_config)
        return default_config
    
    def _save_config(self, config: Dict[str, Any]) -> None:
        """Save configuration to file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(config, f, indent=2)
            logger.info(f"✅ Configuration saved to {self.config_file}")
        except Exception as e:
            logger.error(f"❌ Failed to save configuration: {e}")
    
    def get_api_key(self, provider: str) -> Optional[str]:
        """
        Get API key for a specific provider
        
        Args:
            provider (str): API provider name (groq, openai, anthropic, etc.)
            
        Returns:
            Optional[str]: API key if available, None otherwise
        """
        # First check environment variables
        env_key = f"{provider.upper()}_API_KEY"
        env_value = os.getenv(env_key)
        if env_value:
            logger.info(f"✅ Using {provider} API key from environment variable")
            return env_value
        
        # Then check config file
        if provider in self.config.get("apis", {}):
            api_config = self.config["apis"][provider]
            api_key = api_config.get("api_key", "")
            if api_key:
                logger.info(f"✅ Using {provider} API key from config file")
                return api_key
        
        logger.warning(f"⚠️ No API key found for {provider}")
        return None
    
    def set_api_key(self, provider: str, api_key: str) -> bool:
        """
        Set API key for a specific provider
        
        Args:
            provider (str): API provider name
            api_key (str): API key value
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            if "apis" not in self.config:
                self.config["apis"] = {}
            
            if provider not in self.config["apis"]:
                self.config["apis"][provider] = {}
            
            self.config["apis"][provider]["api_key"] = api_key
            self.config["apis"][provider]["enabled"] = bool(api_key)
            
            self._save_config(self.config)
            logger.info(f"✅ API key set for {provider}")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to set API key for {provider}: {e}")
            return False
    
    def get_api_config(self, provider: str) -> Dict[str, Any]:
        """
        Get full API configuration for a provider
        
        Args:
            provider (str): API provider name
            
        Returns:
            Dict[str, Any]: Full API configuration
        """
        return self.config.get("apis", {}).get(provider, {})
    
    def set_api_config(self, provider: str, config: Dict[str, Any]) -> bool:
        """
        Set full API configuration for a provider
        
        Args:
            provider (str): API provider name
            config (Dict[str, Any]): API configuration
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            if "apis" not in self.config:
                self.config["apis"] = {}
            
            self.config["apis"][provider] = config
            self._save_config(self.config)
            logger.info(f"✅ API configuration set for {provider}")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to set API configuration for {provider}: {e}")
            return False
    
    def is_api_enabled(self, provider: str) -> bool:
        """
        Check if an API provider is enabled
        
        Args:
            provider (str): API provider name
            
        Returns:
            bool: True if enabled, False otherwise
        """
        # Check if API key exists
        api_key = self.get_api_key(provider)
        if not api_key:
            return False
        
        # Check if explicitly disabled
        api_config = self.get_api_config(provider)
        return api_config.get("enabled", True)
    
    def get_app_setting(self, key: str, default: Any = None) -> Any:
        """
        Get application setting
        
        Args:
            key (str): Setting key
            default (Any): Default value if not found
            
        Returns:
            Any: Setting value
        """
        return self.config.get("app_settings", {}).get(key, default)
    
    def set_app_setting(self, key: str, value: Any) -> bool:
        """
        Set application setting
        
        Args:
            key (str): Setting key
            value (Any): Setting value
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            if "app_settings" not in self.config:
                self.config["app_settings"] = {}
            
            self.config["app_settings"][key] = value
            self._save_config(self.config)
            logger.info(f"✅ App setting '{key}' updated")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to set app setting '{key}': {e}")
            return False
    
    def get_ai_setting(self, key: str, default: Any = None) -> Any:
        """
        Get AI setting
        
        Args:
            key (str): Setting key
            default (Any): Default value if not found
            
        Returns:
            Any: Setting value
        """
        return self.config.get("ai_settings", {}).get(key, default)
    
    def set_ai_setting(self, key: str, value: Any) -> bool:
        """
        Set AI setting
        
        Args:
            key (str): Setting key
            value (Any): Setting value
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            if "ai_settings" not in self.config:
                self.config["ai_settings"] = {}
            
            self.config["ai_settings"][key] = value
            self._save_config(self.config)
            logger.info(f"✅ AI setting '{key}' updated")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to set AI setting '{key}': {e}")
            return False
    
    def list_available_apis(self) -> Dict[str, bool]:
        """
        List all available APIs and their enabled status
        
        Returns:
            Dict[str, bool]: Dictionary of API providers and their enabled status
        """
        apis = {}
        for provider in self.config.get("apis", {}):
            apis[provider] = self.is_api_enabled(provider)
        return apis
    
    def validate_config(self) -> Dict[str, Any]:
        """
        Validate the current configuration
        
        Returns:
            Dict[str, Any]: Validation results
        """
        results = {
            "valid": True,
            "errors": [],
            "warnings": [],
            "available_apis": []
        }
        
        # Check if any API is configured
        available_apis = self.list_available_apis()
        enabled_apis = [api for api, enabled in available_apis.items() if enabled]
        
        if not enabled_apis:
            results["warnings"].append("No API providers are configured and enabled")
        
        results["available_apis"] = enabled_apis
        
        # Check required app settings
        required_settings = ["secret_key"]
        for setting in required_settings:
            if not self.get_app_setting(setting):
                results["errors"].append(f"Missing required app setting: {setting}")
                results["valid"] = False
        
        return results
    
    def export_config(self, include_keys: bool = False) -> Dict[str, Any]:
        """
        Export configuration (optionally excluding sensitive data)
        
        Args:
            include_keys (bool): Whether to include API keys in export
            
        Returns:
            Dict[str, Any]: Configuration data
        """
        export_config = self.config.copy()
        
        if not include_keys:
            # Remove API keys from export
            for provider in export_config.get("apis", {}):
                if "api_key" in export_config["apis"][provider]:
                    export_config["apis"][provider]["api_key"] = "***HIDDEN***"
        
        return export_config
    
    def import_config(self, config_data: Dict[str, Any]) -> bool:
        """
        Import configuration from dictionary
        
        Args:
            config_data (Dict[str, Any]): Configuration data to import
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            self.config = config_data
            self._save_config(self.config)
            logger.info("✅ Configuration imported successfully")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to import configuration: {e}")
            return False

# Global configuration instance
config = APIConfig()

# Convenience functions for easy access
def get_api_key(provider: str) -> Optional[str]:
    """Get API key for a provider"""
    return config.get_api_key(provider)

def set_api_key(provider: str, api_key: str) -> bool:
    """Set API key for a provider"""
    return config.set_api_key(provider, api_key)

def is_api_enabled(provider: str) -> bool:
    """Check if an API provider is enabled"""
    return config.is_api_enabled(provider)

def get_app_setting(key: str, default: Any = None) -> Any:
    """Get application setting"""
    return config.get_app_setting(key, default)

def get_ai_setting(key: str, default: Any = None) -> Any:
    """Get AI setting"""
    return config.get_ai_setting(key, default)

# Example usage and setup
def setup_example():
    """Example setup function"""
    print("🔧 Setting up CodeGenius API Configuration")
    print("=" * 50)
    
    # Set up Groq API key
    groq_key = input("Enter your Groq API key (or press Enter to skip): ").strip()
    if groq_key:
        config.set_api_key("groq", groq_key)
        print("✅ Groq API key configured")
    else:
        print("⚠️ Groq API key not set")
    
    # Set up Gemini API key
    gemini_key = input("Enter your Gemini API key (or press Enter to skip): ").strip()
    if gemini_key:
        config.set_api_key("gemini", gemini_key)
        print("✅ Gemini API key configured")
    else:
        print("⚠️ Gemini API key not set")
    
    # Set up Hugging Face API key
    huggingface_key = input("Enter your Hugging Face API key (or press Enter to skip): ").strip()
    if huggingface_key:
        config.set_api_key("huggingface", huggingface_key)
        print("✅ Hugging Face API key configured")
    else:
        print("⚠️ Hugging Face API key not set")
    
    # Validate configuration
    validation = config.validate_config()
    print(f"\n📊 Configuration Validation:")
    print(f"Valid: {validation['valid']}")
    print(f"Available APIs: {validation['available_apis']}")
    
    if validation['errors']:
        print(f"Errors: {validation['errors']}")
    
    if validation['warnings']:
        print(f"Warnings: {validation['warnings']}")
    
    print("\n🎉 Configuration setup complete!")

if __name__ == "__main__":
    setup_example() 