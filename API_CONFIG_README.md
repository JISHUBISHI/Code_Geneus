# 🔑 API Configuration Guide

This guide explains how to set up and manage API keys for the CodeGenius project using the centralized configuration system.

## 📁 Files Overview

- **`config.py`** - Main configuration management system
- **`manage_apis.py`** - Command-line tool for managing API keys
- **`api_keys.json`** - JSON file storing your API keys (created automatically)

## 🚀 Quick Start

### 1. Interactive Setup (Recommended)
```bash
python manage_apis.py setup
```

This will guide you through setting up all available API providers interactively.

### 2. Command Line Setup
```bash
# Set Groq API key
python manage_apis.py set --provider groq --key "your-groq-api-key"

# Set OpenAI API key
python manage_apis.py set --provider openai --key "your-openai-api-key"

# Set Anthropic API key
python manage_apis.py set --provider anthropic --key "your-anthropic-api-key"
```

### 3. Check Status
```bash
python manage_apis.py status
```

## 🔧 Available Commands

| Command | Description | Example |
|---------|-------------|---------|
| `status` | Show current API configuration | `python manage_apis.py status` |
| `setup` | Interactive setup wizard | `python manage_apis.py setup` |
| `set` | Set API key for provider | `python manage_apis.py set -p groq -k "your-key"` |
| `get` | Get API key (masked) | `python manage_apis.py get -p groq` |
| `test` | Test if API is configured | `python manage_apis.py test -p groq` |

## 🔐 Supported API Providers

### 1. **Groq** (Recommended)
- **Model**: Llama3-70B-8192
- **Speed**: Very Fast
- **Cost**: Low
- **Get API Key**: [Groq Console](https://console.groq.com/)

### 2. **OpenAI**
- **Model**: GPT-4
- **Speed**: Fast
- **Cost**: Medium
- **Get API Key**: [OpenAI Platform](https://platform.openai.com/)

### 3. **Anthropic**
- **Model**: Claude-3-Sonnet
- **Speed**: Fast
- **Cost**: Medium
- **Get API Key**: [Anthropic Console](https://console.anthropic.com/)

### 4. **Hugging Face**
- **Model**: Llama-2-70B
- **Speed**: Variable
- **Cost**: Low
- **Get API Key**: [Hugging Face](https://huggingface.co/settings/tokens)

## 📝 Configuration File Structure

The `api_keys.json` file is automatically created with this structure:

```json
{
  "apis": {
    "groq": {
      "api_key": "your-groq-api-key",
      "enabled": true,
      "model": "llama3-70b-8192",
      "temperature": 0.1,
      "max_tokens": 8192
    },
    "openai": {
      "api_key": "your-openai-api-key",
      "enabled": true,
      "model": "gpt-4",
      "temperature": 0.1,
      "max_tokens": 4096
    }
  },
  "app_settings": {
    "debug": true,
    "host": "0.0.0.0",
    "port": 5000,
    "secret_key": "your-secret-key-here"
  },
  "ai_settings": {
    "default_provider": "groq",
    "fallback_enabled": true,
    "cache_enabled": true
  }
}
```

## 🔒 Security Features

### 1. **Environment Variable Priority**
API keys from environment variables take precedence over the config file:
```bash
export GROQ_API_KEY="your-key"
export OPENAI_API_KEY="your-key"
```

### 2. **Masked Display**
When viewing API keys, only first and last 4 characters are shown:
```
✅ GROQ API key: gsk_********************abcd
```

### 3. **Secure Storage**
- API keys are stored in a local JSON file
- Never commit `api_keys.json` to version control
- Add `api_keys.json` to your `.gitignore`

## 🐍 Using in Python Code

### Basic Usage
```python
from config import get_api_key, set_api_key, is_api_enabled

# Get API key
api_key = get_api_key("groq")

# Set API key
set_api_key("groq", "your-api-key")

# Check if enabled
if is_api_enabled("groq"):
    print("Groq API is available")
```

### Advanced Usage
```python
from config import config

# Get full configuration
groq_config = config.get_api_config("groq")
print(f"Model: {groq_config['model']}")
print(f"Temperature: {groq_config['temperature']}")

# Set custom configuration
custom_config = {
    "api_key": "your-key",
    "enabled": True,
    "model": "llama3-70b-8192",
    "temperature": 0.2,
    "max_tokens": 4096
}
config.set_api_config("groq", custom_config)
```

## 🔄 Integration with Flask App

The Flask application automatically uses the centralized configuration:

```python
# In app_with_ai.py
from config import get_api_key, is_api_enabled

def initialize_ai():
    if is_api_enabled("groq"):
        api_key = get_api_key("groq")
        # Initialize AI with the key
```

## 🛠️ Troubleshooting

### Common Issues

#### 1. **"No API key found" Error**
```bash
# Solution: Set the API key
python manage_apis.py set --provider groq --key "your-key"
```

#### 2. **"API not enabled" Error**
```bash
# Check status
python manage_apis.py status

# Enable the API
python manage_apis.py set --provider groq --key "your-key"
```

#### 3. **Configuration File Not Found**
The file is created automatically when you first run the configuration. If it's missing:
```bash
python config.py
```

#### 4. **Permission Errors**
Make sure you have write permissions in the project directory:
```bash
# Check permissions
ls -la api_keys.json

# Fix permissions if needed
chmod 600 api_keys.json
```

## 📊 Monitoring and Validation

### Validate Configuration
```python
from config import config

validation = config.validate_config()
print(f"Valid: {validation['valid']}")
print(f"Available APIs: {validation['available_apis']}")
print(f"Errors: {validation['errors']}")
print(f"Warnings: {validation['warnings']}")
```

### Export Configuration (Safe)
```python
# Export without API keys
safe_config = config.export_config(include_keys=False)
print(safe_config)
```

## 🎯 Best Practices

1. **Use Environment Variables for Production**
   ```bash
   export GROQ_API_KEY="your-production-key"
   ```

2. **Regular Key Rotation**
   - Rotate API keys periodically
   - Monitor usage and costs

3. **Backup Configuration**
   ```bash
   cp api_keys.json api_keys.json.backup
   ```

4. **Test Configuration**
   ```bash
   python manage_apis.py test --provider groq
   ```

## 🔗 Related Files

- `config.py` - Main configuration system
- `manage_apis.py` - Command-line management tool
- `ai_integration.py` - AI integration using the config
- `app_with_ai.py` - Flask app using the config
- `test_ai_integration.py` - Tests using the config

## 🆘 Getting Help

If you encounter issues:

1. Check the status: `python manage_apis.py status`
2. Validate configuration: `python config.py`
3. Test individual APIs: `python manage_apis.py test -p groq`
4. Review the logs in the Flask application

The centralized configuration system makes it easy to manage multiple API providers and switch between them seamlessly! 