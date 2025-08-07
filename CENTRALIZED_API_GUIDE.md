# 🔑 Centralized API Configuration System

## 🎯 Overview

I've created a **centralized API configuration system** for your CodeGenius project that allows you to store and manage all your API keys in one place. This system provides:

- **🔐 Secure storage** of API keys in a JSON file
- **🔄 Easy management** through command-line tools
- **🌍 Environment variable support** for production
- **📊 Multiple provider support** (Groq, OpenAI, Anthropic, Hugging Face)
- **✅ Automatic validation** and error checking
- **🔒 Masked display** for security

## 📁 New Files Created

### 1. **`config.py`** - Main Configuration System
- Centralized API key management
- Environment variable priority
- Configuration validation
- Export/import functionality

### 2. **`manage_apis.py`** - Command-Line Management Tool
- Interactive setup wizard
- API key management commands
- Status checking
- Testing functionality

### 3. **`API_CONFIG_README.md`** - Detailed Documentation
- Complete setup guide
- Security best practices
- Troubleshooting guide

### 4. **`example_usage.py`** - Usage Examples
- Basic and advanced usage examples
- Integration patterns
- Best practices

## 🚀 Quick Start Guide

### **Step 1: Set Up Your API Keys**
```bash
# Interactive setup (recommended)
python manage_apis.py setup

# Or set individual keys
python manage_apis.py set --provider groq --key "your-groq-api-key"
python manage_apis.py set --provider openai --key "your-openai-api-key"
```

### **Step 2: Check Status**
```bash
python manage_apis.py status
```

### **Step 3: Run Your Application**
```bash
python app_with_ai.py
```

## 🔧 Available Commands

| Command | Description | Example |
|---------|-------------|---------|
| `status` | Show current configuration | `python manage_apis.py status` |
| `setup` | Interactive setup wizard | `python manage_apis.py setup` |
| `set` | Set API key | `python manage_apis.py set -p groq -k "key"` |
| `get` | Get API key (masked) | `python manage_apis.py get -p groq` |
| `test` | Test API configuration | `python manage_apis.py test -p groq` |

## 🔐 Supported API Providers

| Provider | Model | Speed | Cost | Setup |
|----------|-------|-------|------|-------|
| **Groq** | Llama3-70B | Very Fast | Low | [Get Key](https://console.groq.com/) |
| **OpenAI** | GPT-4 | Fast | Medium | [Get Key](https://platform.openai.com/) |
| **Anthropic** | Claude-3 | Fast | Medium | [Get Key](https://console.anthropic.com/) |
| **Hugging Face** | Llama-2 | Variable | Low | [Get Key](https://huggingface.co/) |

## 🐍 Using in Your Code

### **Basic Usage**
```python
from config import get_api_key, is_api_enabled

# Check if API is available
if is_api_enabled("groq"):
    api_key = get_api_key("groq")
    # Use the API key
```

### **Advanced Usage**
```python
from config import config

# Get full configuration
groq_config = config.get_api_config("groq")
model = groq_config["model"]
temperature = groq_config["temperature"]

# Get app settings
debug_mode = config.get_app_setting("debug")
port = config.get_app_setting("port")
```

## 🔄 Integration with Existing Code

### **Updated Files**
- **`ai_integration.py`** - Now uses centralized config
- **`app_with_ai.py`** - Updated to use centralized config
- **`test_ai_integration.py`** - Compatible with new system

### **Backward Compatibility**
- Environment variables still work (take priority)
- Existing code continues to function
- Gradual migration possible

## 🔒 Security Features

### **1. Environment Variable Priority**
```bash
export GROQ_API_KEY="your-production-key"
```

### **2. Masked Display**
```
✅ GROQ API key: gsk_********************abcd
```

### **3. Secure Storage**
- Local JSON file storage
- Never commit to version control
- Add `api_keys.json` to `.gitignore`

## 📊 Configuration File Structure

The system creates `api_keys.json` automatically:

```json
{
  "apis": {
    "groq": {
      "api_key": "your-key",
      "enabled": true,
      "model": "llama3-70b-8192",
      "temperature": 0.1,
      "max_tokens": 8192
    }
  },
  "app_settings": {
    "debug": true,
    "host": "0.0.0.0",
    "port": 5000
  },
  "ai_settings": {
    "default_provider": "groq",
    "fallback_enabled": true
  }
}
```

## 🎯 Benefits

### **For Development**
- ✅ Easy API key management
- ✅ Multiple provider support
- ✅ Quick setup and testing
- ✅ Secure key storage

### **For Production**
- ✅ Environment variable support
- ✅ Configuration validation
- ✅ Error handling
- ✅ Monitoring capabilities

### **For Teams**
- ✅ Shared configuration
- ✅ Easy onboarding
- ✅ Consistent setup
- ✅ Documentation included

## 🛠️ Troubleshooting

### **Common Issues**

#### **1. "No API key found"**
```bash
# Solution: Set the API key
python manage_apis.py set --provider groq --key "your-key"
```

#### **2. "API not enabled"**
```bash
# Check status
python manage_apis.py status

# Enable the API
python manage_apis.py set --provider groq --key "your-key"
```

#### **3. Import errors**
```bash
# Make sure config.py is in the same directory
ls config.py

# Check Python path
python -c "import config; print('Config loaded successfully')"
```

## 📈 Monitoring and Validation

### **Validate Configuration**
```python
from config import config

validation = config.validate_config()
print(f"Valid: {validation['valid']}")
print(f"Available APIs: {validation['available_apis']}")
```

### **Export Safe Configuration**
```python
# Export without API keys
safe_config = config.export_config(include_keys=False)
```

## 🎉 What You Get

### **Immediate Benefits**
1. **🔑 Centralized API Management** - All keys in one place
2. **🛠️ Easy Setup** - Interactive wizard and commands
3. **🔒 Secure** - Masked display and environment variable support
4. **📊 Multiple Providers** - Support for 4 major AI providers
5. **✅ Validation** - Automatic configuration checking

### **Long-term Benefits**
1. **🔄 Scalable** - Easy to add new providers
2. **📚 Well Documented** - Comprehensive guides and examples
3. **🛡️ Production Ready** - Environment variable support
4. **👥 Team Friendly** - Easy onboarding and sharing

## 🚀 Next Steps

1. **Set up your API keys:**
   ```bash
   python manage_apis.py setup
   ```

2. **Test the configuration:**
   ```bash
   python example_usage.py
   ```

3. **Run your application:**
   ```bash
   python app_with_ai.py
   ```

4. **Check the web interface:**
   ```
   http://localhost:5000
   ```

## 📚 Additional Resources

- **`API_CONFIG_README.md`** - Detailed setup guide
- **`example_usage.py`** - Code examples
- **`manage_apis.py`** - Command-line tool
- **`config.py`** - Main configuration system

---

**🎯 The centralized API configuration system transforms your CodeGenius project into a professional, scalable application with secure API management!** 