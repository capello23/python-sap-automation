# Python SAP Automation Framework

Basic automation framework for SAP Web GUI using Selenium.

## 🎯 Purpose

Educational template demonstrating:
- SAP web login automation
- Exception handling with logging
- Screenshot capture for debugging
- Environment variable configuration

## ⚙️ Features

✅ Automated browser control  
✅ Login flow with error handling  
✅ Logging framework  
✅ Screenshot capture on errors  
✅ Environment variable support  

## 🛠️ Prerequisites

- Python 3.8+
- Chrome browser
- ChromeDriver (installed via webdriver-manager)

## 📦 Installation
```bash
# Clone repository
git clone https://github.com/kszelukowski/python-sap-automation.git
cd python-sap-automation

# Install dependencies
pip install -r requirements.txt

# Configure environment (NEVER commit .env!)
cp .env.example .env
# Edit .env with your credentials
```

## 🚀 Usage
```python
from sap_login_template import SAPAutomation

# Initialize
bot = SAPAutomation(url, username, password)

# Run automation
bot.start_browser()
bot.login()

# Your logic here

bot.close()
```

## 🔒 Security Notes

⚠️ **IMPORTANT:**
- Never commit credentials to Git
- Use environment variables (`.env` file)
- Add `.env` to `.gitignore`
- This is a template - adjust for your environment

## 📁 Project Structure
```
python-sap-automation/
├── sap_login_template.py  # Main automation script
├── requirements.txt       # Python dependencies
├── .env.example          # Environment template
├── .gitignore            # Git exclusions
└── README.md             # Documentation
```

## 👤 Author

**Kacper Szelukowski**  
Python Automation Specialist  
Specializing in SAP process automation

📧 k.szelukowski@gmail.com  
💼 [LinkedIn](https://linkedin.com/in/kszelukowski)

## 📝 License

MIT License - Free to use and modify

## ⚠️ Disclaimer

This is an educational template. Adjust selectors and logic for your specific SAP environment.

---

*Suggestions and improvements welcome!*