"""
SAP Web Automation - Login Template
Generic example for educational purposes

Author: Kacper Szelukowski
Purpose: Template for SAP web GUI automation using Selenium
"""

import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import logging
import time

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('sap_automation.log'),
        logging.StreamHandler()
    ]
)

class SAPAutomation:
    """
    Basic SAP web automation template
    
    This is a generic template for educational purposes.
    Adjust selectors and logic for your specific SAP environment.
    """
    
    def __init__(self, url, username, password):
        """
        Initialize SAP automation
        
        Args:
            url (str): SAP web GUI URL
            username (str): SAP username
            password (str): SAP password
        """
        self.url = url
        self.username = username
        self.password = password
        self.driver = None
        
    def start_browser(self, headless=False):
        """
        Initialize Chrome WebDriver
        
        Args:
            headless (bool): Run browser in headless mode (no GUI)
        """
        try:
            options = webdriver.ChromeOptions()
            options.add_argument('--start-maximized')
            options.add_argument('--disable-blink-features=AutomationControlled')
            
            if headless:
                options.add_argument('--headless')
                options.add_argument('--disable-gpu')
            
            self.driver = webdriver.Chrome(options=options)
            logging.info("Browser started successfully")
            
        except Exception as e:
            logging.error(f"Failed to start browser: {e}")
            raise
    
    def login(self, timeout=10):
        """
        Login to SAP web GUI
        
        Args:
            timeout (int): Maximum wait time for elements (seconds)
            
        Returns:
            bool: True if login successful, False otherwise
        """
        try:
            # Navigate to SAP
            self.driver.get(self.url)
            logging.info(f"Navigated to: {self.url}")
            
            # Wait for page to load
            wait = WebDriverWait(self.driver, timeout)
            
            # IMPORTANT: These selectors are GENERIC examples
            # You MUST adjust them for your SAP environment!
            # Use browser DevTools (F12) to find correct IDs/XPaths
            
            # Example 1: Find username field by ID
            try:
                username_field = wait.until(
                    EC.presence_of_element_located((By.ID, "sap-user"))
                )
            except TimeoutException:
                # Example 2: Try alternative selector (XPath)
                username_field = wait.until(
                    EC.presence_of_element_located(
                        (By.XPATH, "//input[@name='username' or @id='username']")
                    )
                )
            
            # Enter username
            username_field.clear()
            username_field.send_keys(self.username)
            logging.info("Username entered")
            
            # Find password field
            try:
                password_field = self.driver.find_element(By.ID, "sap-password")
            except NoSuchElementException:
                password_field = self.driver.find_element(
                    By.XPATH, "//input[@type='password']"
                )
            
            # Enter password
            password_field.clear()
            password_field.send_keys(self.password)
            logging.info("Password entered")
            
            # Find and click login button
            try:
                login_button = self.driver.find_element(By.ID, "LOGON_BUTTON")
            except NoSuchElementException:
                login_button = self.driver.find_element(
                    By.XPATH, "//button[@type='submit' or contains(text(), 'Log')]"
                )
            
            login_button.click()
            logging.info("Login button clicked")
            
            # Wait for successful login (adjust selector!)
            # Example: Wait for SAP main screen element
            try:
                wait.until(
                    EC.presence_of_element_located((By.ID, "ses[0]"))
                )
                logging.info("Login successful!")
                return True
                
            except TimeoutException:
                logging.warning("Login verification timeout - check if successful")
                self.take_screenshot("login_verification_timeout")
                return False
            
        except Exception as e:
            logging.error(f"Login failed: {e}")
            self.take_screenshot("login_error")
            return False
    
    def navigate_to_transaction(self, tcode, timeout=10):
        """
        Navigate to SAP transaction code
        
        Args:
            tcode (str): Transaction code (e.g., 'MB51', 'ME23N')
            timeout (int): Maximum wait time
            
        Example:
            bot.navigate_to_transaction('MB51')
        """
        try:
            # This is a GENERIC example - adjust for your SAP
            # Find transaction code input field
            wait = WebDriverWait(self.driver, timeout)
            
            tcode_field = wait.until(
                EC.presence_of_element_located(
                    (By.XPATH, "//input[@id='okcd' or @title='Transaction Code']")
                )
            )
            
            tcode_field.clear()
            tcode_field.send_keys(tcode)
            tcode_field.send_keys(u'\ue007')  # Press Enter
            
            logging.info(f"Navigated to transaction: {tcode}")
            time.sleep(2)  # Wait for screen to load
            
        except Exception as e:
            logging.error(f"Failed to navigate to {tcode}: {e}")
            self.take_screenshot(f"tcode_{tcode}_error")
            raise
    
    def take_screenshot(self, filename):
        """
        Save screenshot for debugging
        
        Args:
            filename (str): Screenshot filename (without extension)
        """
        try:
            # Create screenshots directory if doesn't exist
            os.makedirs('./screenshots', exist_ok=True)
            
            filepath = f"./screenshots/{filename}.png"
            self.driver.save_screenshot(filepath)
            logging.info(f"Screenshot saved: {filepath}")
            
        except Exception as e:
            logging.error(f"Failed to save screenshot: {e}")
    
    def close(self):
        """Close browser and cleanup"""
        if self.driver:
            try:
                self.driver.quit()
                logging.info("Browser closed successfully")
            except Exception as e:
                logging.error(f"Error closing browser: {e}")


def main():
    """
    Main function - example usage
    
    IMPORTANT: NEVER hardcode credentials in production!
    Use environment variables instead.
    """
    
    # Load credentials from environment variables
    # Create a .env file (see .env.example) and use python-dotenv
    SAP_URL = os.getenv("SAP_URL", "https://your-sap-server.com")
    SAP_USER = os.getenv("SAP_USERNAME", "your_username")
    SAP_PASS = os.getenv("SAP_PASSWORD", "your_password")
    
    # Check if credentials are set
    if SAP_USER == "your_username" or SAP_PASS == "your_password":
        print("⚠️  WARNING: Using default credentials!")
        print("Please set SAP_URL, SAP_USERNAME, SAP_PASSWORD environment variables")
        print("Or create a .env file (see .env.example)")
        return
    
    # Initialize automation
    bot = SAPAutomation(SAP_URL, SAP_USER, SAP_PASS)
    
    try:
        # Start browser
        bot.start_browser(headless=False)  # Set True for no GUI
        
        # Login
        if bot.login():
            print("✅ Login successful!")
            
            # Example: Navigate to transaction
            # Uncomment and adjust for your needs:
            # bot.navigate_to_transaction('MB51')
            
            # Add your automation logic here
            print("💡 Add your automation steps here!")
            
            # Keep browser open for inspection (remove in production)
            input("Press Enter to close browser...")
            
        else:
            print("❌ Login failed - check logs and screenshots")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        logging.error(f"Main execution error: {e}")
        
    finally:
        # Always close browser
        bot.close()


if __name__ == "__main__":
    main()



