# """
# Beacons of Hope Voting - Google Forms Automation Script
# Updated version with exact HTML selectors from the actual form

# Usage:
#     python3 google_forms_automation_fixed.py
# """

# import sys
# import time
# import logging
# import os
# from datetime import datetime

# # Selenium imports
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.chrome.service import Service as ChromeService
# from selenium.webdriver.chrome.options import Options as ChromeOptions
# from selenium.common.exceptions import (
#     TimeoutException,
#     NoSuchElementException,
#     ElementClickInterceptedException,
#     ElementNotInteractableException
# )

# # Import configuration
# import config


# class GoogleFormsAutomation:
#     """
#     Automation class specifically for Google Forms
#     """
    
#     def __init__(self, headless=False):
#         """Initialize the automation"""
#         self.driver = None
#         self.wait = None
#         self.headless = headless
#         self.setup_logging()
#         self.setup_directories()
        
#     def setup_logging(self):
#         """Setup logging"""
#         os.makedirs(os.path.dirname(config.LOG_FILE), exist_ok=True)
        
#         logging.basicConfig(
#             level=logging.INFO,
#             format='%(asctime)s - %(levelname)s - %(message)s',
#             handlers=[
#                 logging.FileHandler(config.LOG_FILE),
#                 logging.StreamHandler(sys.stdout)
#             ]
#         )
#         self.logger = logging.getLogger(__name__)
#         self.logger.info("="*60)
#         self.logger.info("Google Forms Automation Started")
#         self.logger.info("="*60)
    
#     def setup_directories(self):
#         """Create necessary directories"""
#         os.makedirs(config.SCREENSHOT_DIR, exist_ok=True)
    
#     def setup_browser(self):
#         """Setup Chrome browser"""
#         self.logger.info("Setting up Chrome browser...")
        
#         options = ChromeOptions()
        
#         if self.headless:
#             options.add_argument('--headless')
#             options.add_argument('--disable-gpu')
        
#         options.add_argument('--window-size=1920,1080')
#         options.add_argument('--no-sandbox')
#         options.add_argument('--disable-dev-shm-usage')
#         options.add_argument('--disable-blink-features=AutomationControlled')
#         options.add_experimental_option("excludeSwitches", ["enable-automation"])
#         options.add_experimental_option('useAutomationExtension', False)
        
#         # Try multiple methods to find ChromeDriver
#         driver_paths = [
#             'drivers/chromedriver-mac-x64/chromedriver',
#             '/usr/local/bin/chromedriver',
#             '/opt/homebrew/bin/chromedriver',
#         ]
        
#         driver_found = False
        
#         for driver_path in driver_paths:
#             if os.path.exists(driver_path):
#                 try:
#                     self.logger.info(f"Attempting to use ChromeDriver at: {driver_path}")
#                     service = ChromeService(executable_path=driver_path)
#                     self.driver = webdriver.Chrome(service=service, options=options)
#                     self.logger.info(f"✓ Using ChromeDriver from: {driver_path}")
#                     driver_found = True
#                     break
#                 except Exception as e:
#                     self.logger.info(f"Failed to use {driver_path}: {e}")
#                     continue
        
#         if not driver_found:
#             try:
#                 self.logger.info("Attempting to use system ChromeDriver...")
#                 self.driver = webdriver.Chrome(options=options)
#                 self.logger.info("✓ Using system ChromeDriver")
#                 driver_found = True
#             except Exception as e:
#                 self.logger.info(f"System ChromeDriver not found: {e}")
        
#         if not driver_found:
#             try:
#                 self.logger.info("Attempting to download ChromeDriver...")
#                 from webdriver_manager.chrome import ChromeDriverManager
#                 service = ChromeService(ChromeDriverManager().install())
#                 self.driver = webdriver.Chrome(service=service, options=options)
#                 self.logger.info("✓ Downloaded and using ChromeDriver")
#                 driver_found = True
#             except Exception as e2:
#                 self.logger.error(f"Failed to download ChromeDriver: {e2}")
        
#         if not driver_found:
#             self.logger.error("\n" + "="*60)
#             self.logger.error("❌ ChromeDriver not found!")
#             self.logger.error("="*60)
#             self.logger.error("\nPlease run the setup script first:")
#             self.logger.error("  bash setup_chromedriver.sh")
#             self.logger.error("\nOr install manually:")
#             self.logger.error("  brew install chromedriver")
#             self.logger.error("="*60)
#             raise Exception("ChromeDriver not found")
        
#         # Remove webdriver property
#         self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
#         self.driver.set_page_load_timeout(30)
#         self.driver.implicitly_wait(5)
#         self.wait = WebDriverWait(self.driver, 20)
        
#         self.logger.info("Browser setup completed")
    
#     def load_form(self):
#         """Load the Google Form"""
#         self.logger.info(f"Loading form: {config.FORM_URL}")
        
#         try:
#             self.driver.get(config.FORM_URL)
#             time.sleep(3)
            
#             # Take screenshot of initial page
#             self.take_screenshot("page_loaded")
            
#             # Click on the accordion to expand the form
#             self.logger.info("Looking for accordion to expand...")
#             try:
#                 # XPath for the first accordion item (Beacons of Hope Voting – 4th February)
#                 accordion_xpath = '//summary[@class="wp-block-coblocks-accordion-item__title"][contains(., "Beacons of Hope Voting – 4th February")]'
                
#                 accordion = self.wait.until(
#                     EC.element_to_be_clickable((By.XPATH, accordion_xpath))
#                 )
                
#                 # Scroll to accordion
#                 self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", accordion)
#                 time.sleep(1)
                
#                 # Click to expand
#                 self.logger.info("Clicking accordion to expand form...")
#                 accordion.click()
#                 time.sleep(2)
                
#                 self.logger.info("✓ Accordion expanded")
#                 self.take_screenshot("accordion_expanded")
                
#             except Exception as e:
#                 self.logger.error(f"Error clicking accordion: {str(e)}")
#                 self.take_screenshot("accordion_error")
#                 raise
            
#             # Switch to iframe
#             self.logger.info("Switching to form iframe...")
#             try:
#                 # Wait for iframe to be present
#                 iframe_xpath = '//iframe[contains(@src, "1FAIpQLSeefBMYG8trwS0rx-gkC9JNQntJHwxNv1qXxW-v8uEbzGrUzQ")]'
#                 iframe = self.wait.until(
#                     EC.presence_of_element_located((By.XPATH, iframe_xpath))
#                 )
                
#                 # Switch to iframe
#                 self.driver.switch_to.frame(iframe)
#                 time.sleep(2)
                
#                 self.logger.info("✓ Switched to form iframe")
                
#             except Exception as e:
#                 self.logger.error(f"Error switching to iframe: {str(e)}")
#                 self.take_screenshot("iframe_error")
#                 raise
            
#             # Wait for form to load inside iframe
#             try:
#                 self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "form")))
#                 self.logger.info("✓ Form loaded successfully")
#             except TimeoutException:
#                 self.logger.warning("Form tag not found, but iframe loaded")
            
#             # Take screenshot of loaded form
#             self.take_screenshot("form_loaded")
            
#         except Exception as e:
#             self.logger.error(f"Error loading form: {str(e)}")
#             self.take_screenshot("form_load_error")
#             raise
    
#     def fill_text_field_by_aria_label(self, field_name, value, aria_labelledby):
#         """Fill a text input field using aria-labelledby attribute"""
#         try:
#             self.logger.info(f"Filling '{field_name}' with: {value}")
            
#             # Build XPath using aria-labelledby
#             xpath = f'//input[@aria-labelledby="{aria_labelledby}"]'
            
#             element = self.wait.until(
#                 EC.presence_of_element_located((By.XPATH, xpath))
#             )
            
#             # Scroll into view
#             self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
#             time.sleep(0.5)
            
#             # Wait for element to be interactable
#             self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            
#             # Clear and fill
#             element.clear()
#             time.sleep(0.2)
#             element.send_keys(value)
            
#             time.sleep(0.3)
#             self.logger.info(f"✓ Filled '{field_name}'")
#             return True
            
#         except Exception as e:
#             self.logger.error(f"✗ Error filling '{field_name}': {str(e)}")
#             self.take_screenshot(f"error_{field_name.replace(' ', '_')}")
#             return False
    
#     def select_radio_by_data_value(self, field_name, value):
#         """Select a radio button using data-value attribute"""
#         try:
#             self.logger.info(f"Selecting '{field_name}': {value}")
            
#             # Build XPath using data-value
#             xpath = f'//div[@data-value="{value}"][@role="radio"]'
            
#             element = self.wait.until(
#                 EC.presence_of_element_located((By.XPATH, xpath))
#             )
            
#             # Scroll into view
#             self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
#             time.sleep(0.5)
            
#             # Wait for element to be clickable
#             self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            
#             # Click the radio button
#             try:
#                 element.click()
#             except (ElementClickInterceptedException, ElementNotInteractableException):
#                 # Try JavaScript click if normal click fails
#                 self.driver.execute_script("arguments[0].click();", element)
            
#             time.sleep(0.3)
#             self.logger.info(f"✓ Selected '{field_name}'")
#             return True
            
#         except Exception as e:
#             self.logger.error(f"✗ Error selecting '{field_name}': {str(e)}")
#             self.take_screenshot(f"error_{field_name.replace(' ', '_')}")
#             return False
    
#     def fill_form(self, data):
#         """Fill the entire form"""
#         self.logger.info("\n" + "="*60)
#         self.logger.info("Starting form fill process...")
#         self.logger.info("="*60 + "\n")
        
#         success_count = 0
#         total_fields = 11  # Total required fields
        
#         # 1. First Name
#         if self.fill_text_field_by_aria_label("First Name", data['first_name'], "i1 i4"):
#             success_count += 1
        
#         # 2. Last Name
#         if self.fill_text_field_by_aria_label("Last Name", data['last_name'], "i6 i9"):
#             success_count += 1
        
#         # 3. Designation
#         if self.fill_text_field_by_aria_label("Designation", data['designation'], "i11 i14"):
#             success_count += 1
        
#         # 4. Email Address
#         if self.fill_text_field_by_aria_label("Email Address", data['email'], "i16 i19"):
#             success_count += 1
        
#         # 5. Organisation Name
#         if self.fill_text_field_by_aria_label("Organisation Name", data['organization_name'], "i21 i24"):
#             success_count += 1
        
#         # 6. Organisation City
#         if self.fill_text_field_by_aria_label("Organisation City", data['organization_city'], "i26 i29"):
#             success_count += 1
        
#         # 7. Organisation State (Radio button)
#         if self.select_radio_by_data_value("Organisation State", data['organization_state']):
#             success_count += 1
        
#         # 8. Mobile Number
#         if self.fill_text_field_by_aria_label("Mobile Number", data['mobile_number'], "i144 i147"):
#             success_count += 1
        
#         # 9. List of Projects (Radio button) - FIXED PROJECT
#         if self.select_radio_by_data_value("List of Projects", data['project_choice']):
#             success_count += 1
        
#         # 10. Terms & Conditions (Radio button)
#         if self.select_radio_by_data_value("Terms & Conditions", data['terms_acceptance']):
#             success_count += 1
        
#         # 11. Captcha (50+20=?)
#         if self.fill_text_field_by_aria_label("Captcha", data['captcha'], "i216 i219"):
#             success_count += 1
        
#         self.logger.info(f"\n{'='*60}")
#         self.logger.info(f"Form Fill Summary: {success_count}/{total_fields} fields filled")
#         self.logger.info(f"{'='*60}\n")
        
#         # Take screenshot after filling
#         self.take_screenshot("form_filled")
        
#         return success_count == total_fields
    
#     def submit_form(self):
#         """Submit the form"""
#         try:
#             self.logger.info("Submitting form...")
            
#             # Take screenshot before submission
#             self.take_screenshot("before_submit")
            
#             # Find submit button using jsname attribute
#             submit_xpath = '//div[@jsname="M2UYVd"][@role="button"]'
            
#             submit_button = self.wait.until(
#                 EC.element_to_be_clickable((By.XPATH, submit_xpath))
#             )
            
#             # Scroll to submit button
#             self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_button)
#             time.sleep(1)
            
#             # Click submit
#             try:
#                 submit_button.click()
#             except (ElementClickInterceptedException, ElementNotInteractableException):
#                 self.driver.execute_script("arguments[0].click();", submit_button)
            
#             self.logger.info("Submit button clicked")
            
#             # Wait for submission to complete
#             time.sleep(3)
            
#             # Check for success message
#             try:
#                 success_element = self.wait.until(
#                     EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Your response has been recorded') or contains(text(), 'submitted')]"))
#                 )
#                 self.logger.info("✓ Form submitted successfully!")
#                 self.take_screenshot("submit_success")
#                 return True
#             except TimeoutException:
#                 # Check if we're on a confirmation page
#                 if "formResponse" in self.driver.current_url:
#                     self.logger.info("✓ Form submitted successfully (confirmation page detected)")
#                     self.take_screenshot("submit_success")
#                     return True
#                 else:
#                     self.logger.warning("Could not confirm submission")
#                     self.take_screenshot("submit_uncertain")
#                     return False
            
#         except Exception as e:
#             self.logger.error(f"✗ Error submitting form: {str(e)}")
#             self.take_screenshot("submit_error")
#             return False
    
#     def take_screenshot(self, name):
#         """Take a screenshot"""
#         try:
#             timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#             filename = f"{name}_{timestamp}.png"
#             filepath = os.path.join(config.SCREENSHOT_DIR, filename)
            
#             self.driver.save_screenshot(filepath)
#             self.logger.info(f"📸 Screenshot saved: {filepath}")
            
#         except Exception as e:
#             self.logger.error(f"Failed to take screenshot: {str(e)}")
    
#     def run(self, data=None):
#         """Run the complete automation"""
#         if data is None:
#             data = config.MANUAL_DATA
        
#         try:
#             self.setup_browser()
#             self.load_form()
            
#             if self.fill_form(data):
#                 if self.submit_form():
#                     self.logger.info("\n" + "="*60)
#                     self.logger.info("✓ AUTOMATION COMPLETED SUCCESSFULLY!")
#                     self.logger.info("="*60 + "\n")
#                     return True
#                 else:
#                     self.logger.error("\n" + "="*60)
#                     self.logger.error("✗ Form submission failed")
#                     self.logger.error("="*60 + "\n")
#                     return False
#             else:
#                 self.logger.error("\n" + "="*60)
#                 self.logger.error("✗ Form filling incomplete")
#                 self.logger.error("="*60 + "\n")
#                 return False
                
#         except Exception as e:
#             self.logger.error(f"\n{'='*60}")
#             self.logger.error(f"✗ AUTOMATION FAILED: {str(e)}")
#             self.logger.error(f"{'='*60}\n")
#             return False
#         finally:
#             if config.CLOSE_BROWSER_ON_COMPLETION:
#                 time.sleep(3)
#                 self.close()
#             else:
#                 self.logger.info("\n⚠️  Browser left open for inspection (CLOSE_BROWSER_ON_COMPLETION=False)")
#                 self.logger.info("Close manually when done.\n")
    
#     def close(self):
#         """Close the browser"""
#         if self.driver:
#             try:
#                 self.driver.quit()
#                 self.logger.info("Browser closed")
#             except Exception as e:
#                 self.logger.error(f"Error closing browser: {str(e)}")


# def main():
#     """Main function"""
#     print("\n" + "="*60)
#     print("BEACONS OF HOPE VOTING - GOOGLE FORMS AUTOMATION")
#     print("="*60 + "\n")
    
#     # Create automation instance
#     automation = GoogleFormsAutomation(headless=False)
    
#     try:
#         # Run automation
#         success = automation.run()
        
#         if success:
#             print("\n✓ Automation completed successfully!")
#             print("Check logs/automation.log for details")
#             print("Check screenshots/ folder for screenshots\n")
#         else:
#             print("\n✗ Automation failed!")
#             print("Check logs/automation.log for error details")
#             print("Check screenshots/ folder for error screenshots\n")
#             sys.exit(1)
    
#     except KeyboardInterrupt:
#         print("\n\nAutomation interrupted by user")
#         automation.close()
#     except Exception as e:
#         print(f"\nFatal error: {str(e)}")
#         automation.close()
#         sys.exit(1)


# if __name__ == "__main__":
#     main()


"""
Beacons of Hope Voting - Google Forms Automation Script
Updated version with exact HTML selectors from the actual form
Now with multithreading support for parallel submissions

Usage:
    python3 google_forms_automation_fixed.py
"""

import sys
import time
import logging
import os
from datetime import datetime
from threading import Thread, Lock
from queue import Queue
from concurrent.futures import ThreadPoolExecutor, as_completed

# Selenium imports
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    ElementClickInterceptedException,
    ElementNotInteractableException
)

# Import configuration
import config

# Global lock for thread-safe logging
log_lock = Lock()


class GoogleFormsAutomation:
    """
    Automation class specifically for Google Forms
    """
    
    def __init__(self, headless=False, thread_id=None):
        """Initialize the automation"""
        self.driver = None
        self.wait = None
        self.headless = headless
        self.thread_id = thread_id if thread_id else "Main"
        self.setup_logging()
        self.setup_directories()
        
    def setup_logging(self):
        """Setup logging"""
        os.makedirs(os.path.dirname(config.LOG_FILE), exist_ok=True)
        
        # Create a thread-specific logger
        logger_name = f"{__name__}_{self.thread_id}"
        self.logger = logging.getLogger(logger_name)
        
        # Only add handlers if they don't exist
        if not self.logger.handlers:
            self.logger.setLevel(logging.INFO)
            
            # File handler
            file_handler = logging.FileHandler(config.LOG_FILE)
            file_handler.setFormatter(logging.Formatter('%(asctime)s - [Thread-%(thread_id)s] - %(levelname)s - %(message)s'))
            self.logger.addHandler(file_handler)
            
            # Console handler
            console_handler = logging.StreamHandler(sys.stdout)
            console_handler.setFormatter(logging.Formatter('%(asctime)s - [Thread-%(thread_id)s] - %(levelname)s - %(message)s'))
            self.logger.addHandler(console_handler)
        
        # Store thread_id in logger for formatting
        self.logger = logging.LoggerAdapter(self.logger, {'thread_id': self.thread_id})
        
        self.logger.info("="*60)
        self.logger.info(f"Google Forms Automation Started (Thread: {self.thread_id})")
        self.logger.info("="*60)
    
    def setup_directories(self):
        """Create necessary directories"""
        os.makedirs(config.SCREENSHOT_DIR, exist_ok=True)
    
    def setup_browser(self):
        """Setup Chrome browser"""
        self.logger.info("Setting up Chrome browser...")
        
        options = ChromeOptions()
        
        if self.headless:
            options.add_argument('--headless')
            options.add_argument('--disable-gpu')
        
        options.add_argument('--window-size=1920,1080')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        # Try multiple methods to find ChromeDriver
        driver_paths = [
            'drivers/chromedriver-mac-x64/chromedriver',
            '/usr/local/bin/chromedriver',
            '/opt/homebrew/bin/chromedriver',
        ]
        
        driver_found = False
        
        for driver_path in driver_paths:
            if os.path.exists(driver_path):
                try:
                    self.logger.info(f"Attempting to use ChromeDriver at: {driver_path}")
                    service = ChromeService(executable_path=driver_path)
                    self.driver = webdriver.Chrome(service=service, options=options)
                    self.logger.info(f"✓ Using ChromeDriver from: {driver_path}")
                    driver_found = True
                    break
                except Exception as e:
                    self.logger.info(f"Failed to use {driver_path}: {e}")
                    continue
        
        if not driver_found:
            try:
                self.logger.info("Attempting to use system ChromeDriver...")
                self.driver = webdriver.Chrome(options=options)
                self.logger.info("✓ Using system ChromeDriver")
                driver_found = True
            except Exception as e:
                self.logger.info(f"System ChromeDriver not found: {e}")
        
        if not driver_found:
            try:
                self.logger.info("Attempting to download ChromeDriver...")
                from webdriver_manager.chrome import ChromeDriverManager
                service = ChromeService(ChromeDriverManager().install())
                self.driver = webdriver.Chrome(service=service, options=options)
                self.logger.info("✓ Downloaded and using ChromeDriver")
                driver_found = True
            except Exception as e2:
                self.logger.error(f"Failed to download ChromeDriver: {e2}")
        
        if not driver_found:
            self.logger.error("\n" + "="*60)
            self.logger.error("❌ ChromeDriver not found!")
            self.logger.error("="*60)
            self.logger.error("\nPlease run the setup script first:")
            self.logger.error("  bash setup_chromedriver.sh")
            self.logger.error("\nOr install manually:")
            self.logger.error("  brew install chromedriver")
            self.logger.error("="*60)
            raise Exception("ChromeDriver not found")
        
        # Remove webdriver property
        self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        self.driver.set_page_load_timeout(30)
        self.driver.implicitly_wait(5)
        self.wait = WebDriverWait(self.driver, 20)
        
        self.logger.info("Browser setup completed")
    
    def load_form(self):
        """Load the Google Form"""
        self.logger.info(f"Loading form: {config.FORM_URL}")
        
        try:
            self.driver.get(config.FORM_URL)
            time.sleep(3)
            
            # Take screenshot of initial page
            self.take_screenshot("page_loaded")
            
            # Click on the accordion to expand the form
            self.logger.info("Looking for accordion to expand...")
            try:
                # XPath for the first accordion item (Beacons of Hope Voting – 4th February)
                accordion_xpath = '//summary[@class="wp-block-coblocks-accordion-item__title"][contains(., "Beacons of Hope Voting – 4th February")]'
                
                accordion = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, accordion_xpath))
                )
                
                # Scroll to accordion
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", accordion)
                time.sleep(1)
                
                # Click to expand
                self.logger.info("Clicking accordion to expand form...")
                accordion.click()
                time.sleep(2)
                
                self.logger.info("✓ Accordion expanded")
                self.take_screenshot("accordion_expanded")
                
            except Exception as e:
                self.logger.error(f"Error clicking accordion: {str(e)}")
                self.take_screenshot("accordion_error")
                raise
            
            # Switch to iframe
            self.logger.info("Switching to form iframe...")
            try:
                # Wait for iframe to be present
                iframe_xpath = '//iframe[contains(@src, "1FAIpQLSeefBMYG8trwS0rx-gkC9JNQntJHwxNv1qXxW-v8uEbzGrUzQ")]'
                iframe = self.wait.until(
                    EC.presence_of_element_located((By.XPATH, iframe_xpath))
                )
                
                # Switch to iframe
                self.driver.switch_to.frame(iframe)
                time.sleep(2)
                
                self.logger.info("✓ Switched to form iframe")
                
            except Exception as e:
                self.logger.error(f"Error switching to iframe: {str(e)}")
                self.take_screenshot("iframe_error")
                raise
            
            # Wait for form to load inside iframe
            try:
                self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "form")))
                self.logger.info("✓ Form loaded successfully")
            except TimeoutException:
                self.logger.warning("Form tag not found, but iframe loaded")
            
            # Take screenshot of loaded form
            self.take_screenshot("form_loaded")
            
        except Exception as e:
            self.logger.error(f"Error loading form: {str(e)}")
            self.take_screenshot("form_load_error")
            raise
    
    def fill_text_field_by_aria_label(self, field_name, value, aria_labelledby):
        """Fill a text input field using aria-labelledby attribute"""
        try:
            self.logger.info(f"Filling '{field_name}' with: {value}")
            
            # Build XPath using aria-labelledby
            xpath = f'//input[@aria-labelledby="{aria_labelledby}"]'
            
            element = self.wait.until(
                EC.presence_of_element_located((By.XPATH, xpath))
            )
            
            # Scroll into view
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            time.sleep(0.5)
            
            # Wait for element to be interactable
            self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            
            # Clear and fill
            element.clear()
            time.sleep(0.2)
            element.send_keys(value)
            
            time.sleep(0.3)
            self.logger.info(f"✓ Filled '{field_name}'")
            return True
            
        except Exception as e:
            self.logger.error(f"✗ Error filling '{field_name}': {str(e)}")
            self.take_screenshot(f"error_{field_name.replace(' ', '_')}")
            return False
    
    def select_radio_by_data_value(self, field_name, value):
        """Select a radio button using data-value attribute"""
        try:
            self.logger.info(f"Selecting '{field_name}': {value}")
            
            # Build XPath using data-value
            xpath = f'//div[@data-value="{value}"][@role="radio"]'
            
            element = self.wait.until(
                EC.presence_of_element_located((By.XPATH, xpath))
            )
            
            # Scroll into view
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            time.sleep(0.5)
            
            # Wait for element to be clickable
            self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            
            # Click the radio button
            try:
                element.click()
            except (ElementClickInterceptedException, ElementNotInteractableException):
                # Try JavaScript click if normal click fails
                self.driver.execute_script("arguments[0].click();", element)
            
            time.sleep(0.3)
            self.logger.info(f"✓ Selected '{field_name}'")
            return True
            
        except Exception as e:
            self.logger.error(f"✗ Error selecting '{field_name}': {str(e)}")
            self.take_screenshot(f"error_{field_name.replace(' ', '_')}")
            return False
    
    def fill_form(self, data):
        """Fill the entire form"""
        self.logger.info("\n" + "="*60)
        self.logger.info("Starting form fill process...")
        self.logger.info("="*60 + "\n")
        
        success_count = 0
        total_fields = 11  # Total required fields
        
        # 1. First Name
        if self.fill_text_field_by_aria_label("First Name", data['first_name'], "i1 i4"):
            success_count += 1
        
        # 2. Last Name
        if self.fill_text_field_by_aria_label("Last Name", data['last_name'], "i6 i9"):
            success_count += 1
        
        # 3. Designation
        if self.fill_text_field_by_aria_label("Designation", data['designation'], "i11 i14"):
            success_count += 1
        
        # 4. Email Address
        if self.fill_text_field_by_aria_label("Email Address", data['email'], "i16 i19"):
            success_count += 1
        
        # 5. Organisation Name
        if self.fill_text_field_by_aria_label("Organisation Name", data['organization_name'], "i21 i24"):
            success_count += 1
        
        # 6. Organisation City
        if self.fill_text_field_by_aria_label("Organisation City", data['organization_city'], "i26 i29"):
            success_count += 1
        
        # 7. Organisation State (Radio button)
        if self.select_radio_by_data_value("Organisation State", data['organization_state']):
            success_count += 1
        
        # 8. Mobile Number
        if self.fill_text_field_by_aria_label("Mobile Number", data['mobile_number'], "i144 i147"):
            success_count += 1
        
        # 9. List of Projects (Radio button) - FIXED PROJECT
        if self.select_radio_by_data_value("List of Projects", data['project_choice']):
            success_count += 1
        
        # 10. Terms & Conditions (Radio button)
        if self.select_radio_by_data_value("Terms & Conditions", data['terms_acceptance']):
            success_count += 1
        
        # 11. Captcha (50+20=?)
        if self.fill_text_field_by_aria_label("Captcha", data['captcha'], "i216 i219"):
            success_count += 1
        
        self.logger.info(f"\n{'='*60}")
        self.logger.info(f"Form Fill Summary: {success_count}/{total_fields} fields filled")
        self.logger.info(f"{'='*60}\n")
        
        # Take screenshot after filling
        self.take_screenshot("form_filled")
        
        return success_count == total_fields
    
    def submit_form(self):
        """Submit the form"""
        try:
            self.logger.info("Submitting form...")
            
            # Take screenshot before submission
            self.take_screenshot("before_submit")
            
            # Find submit button using jsname attribute
            submit_xpath = '//div[@jsname="M2UYVd"][@role="button"]'
            
            submit_button = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, submit_xpath))
            )
            
            # Scroll to submit button
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_button)
            time.sleep(1)
            
            # Click submit
            try:
                submit_button.click()
            except (ElementClickInterceptedException, ElementNotInteractableException):
                self.driver.execute_script("arguments[0].click();", submit_button)
            
            self.logger.info("Submit button clicked")
            
            # Wait for submission to complete
            time.sleep(3)
            
            # Check for success message
            try:
                success_element = self.wait.until(
                    EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Your response has been recorded') or contains(text(), 'submitted')]"))
                )
                self.logger.info("✓ Form submitted successfully!")
                self.take_screenshot("submit_success")
                return True
            except TimeoutException:
                # Check if we're on a confirmation page
                if "formResponse" in self.driver.current_url:
                    self.logger.info("✓ Form submitted successfully (confirmation page detected)")
                    self.take_screenshot("submit_success")
                    return True
                else:
                    self.logger.warning("Could not confirm submission")
                    self.take_screenshot("submit_uncertain")
                    return False
            
        except Exception as e:
            self.logger.error(f"✗ Error submitting form: {str(e)}")
            self.take_screenshot("submit_error")
            return False
    
    def take_screenshot(self, name):
        """Take a screenshot"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            filename = f"{name}_thread{self.thread_id}_{timestamp}.png"
            filepath = os.path.join(config.SCREENSHOT_DIR, filename)
            
            self.driver.save_screenshot(filepath)
            self.logger.info(f"📸 Screenshot saved: {filepath}")
            
        except Exception as e:
            self.logger.error(f"Failed to take screenshot: {str(e)}")
    
    def submit_another_response(self):
        """Click 'Submit another response' link to fill another form"""
        try:
            self.logger.info("Looking for 'Submit another response' link...")
            
            # Wait a bit for the confirmation page to load
            time.sleep(2)
            
            # Try to find the "Submit another response" link
            try:
                # Common XPaths for the link
                xpaths = [
                    '//a[contains(text(), "Submit another response")]',
                    '//a[contains(text(), "submit another")]',
                    '//a[@href and contains(@href, "viewform")]'
                ]
                
                link_found = False
                for xpath in xpaths:
                    try:
                        link = self.wait.until(
                            EC.element_to_be_clickable((By.XPATH, xpath))
                        )
                        
                        # Scroll to link
                        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", link)
                        time.sleep(0.5)
                        
                        # Click the link
                        link.click()
                        self.logger.info("✓ Clicked 'Submit another response'")
                        link_found = True
                        break
                    except:
                        continue
                
                if not link_found:
                    self.logger.warning("'Submit another response' link not found, reloading form...")
                    # Reload the form from scratch
                    self.driver.switch_to.default_content()  # Exit iframe
                    self.load_form()
                    return True
                
                # Wait for form to reload
                time.sleep(2)
                
                return True
                
            except Exception as e:
                self.logger.warning(f"Could not find 'Submit another response' link: {str(e)}")
                # Reload the form from scratch
                self.driver.switch_to.default_content()  # Exit iframe
                self.load_form()
                return True
                
        except Exception as e:
            self.logger.error(f"Error in submit_another_response: {str(e)}")
            return False
    
    def run_single(self, data):
        """Run automation for a single form submission"""
        try:
            if self.fill_form(data):
                if self.submit_form():
                    return True
                else:
                    self.logger.error("Form submission failed")
                    return False
            else:
                self.logger.error("Form filling incomplete")
                return False
        except Exception as e:
            self.logger.error(f"Error in single submission: {str(e)}")
            return False
    
    def run(self, data_list=None):
        """Run the complete automation (supports single or multiple submissions)"""
        if data_list is None:
            data_list = [config.MANUAL_DATA]
        elif not isinstance(data_list, list):
            data_list = [data_list]
        
        total_submissions = len(data_list)
        successful_submissions = 0
        failed_submissions = 0
        
        try:
            self.setup_browser()
            self.load_form()
            
            self.logger.info("\n" + "="*60)
            self.logger.info(f"STARTING BULK SUBMISSION: {total_submissions} forms")
            self.logger.info("="*60 + "\n")
            
            for index, data in enumerate(data_list, 1):
                self.logger.info("\n" + "─"*60)
                self.logger.info(f"SUBMISSION {index}/{total_submissions}")
                self.logger.info(f"Name: {data.get('first_name', 'N/A')} {data.get('last_name', 'N/A')}")
                self.logger.info(f"Email: {data.get('email', 'N/A')}")
                self.logger.info("─"*60 + "\n")
                
                if self.run_single(data):
                    successful_submissions += 1
                    self.logger.info(f"✓ Submission {index}/{total_submissions} completed successfully")
                    
                    # If not the last submission, prepare for next one
                    if index < total_submissions:
                        self.logger.info(f"Preparing for next submission... ({config.DELAY_BETWEEN_SUBMISSIONS}s delay)")
                        
                        if not self.submit_another_response():
                            self.logger.error("Failed to prepare for next submission")
                            failed_submissions += 1
                            break
                        
                        time.sleep(config.DELAY_BETWEEN_SUBMISSIONS)
                else:
                    failed_submissions += 1
                    self.logger.error(f"✗ Submission {index}/{total_submissions} failed")
                    
                    # Try to recover for next submission
                    if index < total_submissions:
                        self.logger.info("Attempting to recover for next submission...")
                        try:
                            self.driver.switch_to.default_content()
                            self.load_form()
                            time.sleep(config.DELAY_BETWEEN_SUBMISSIONS)
                        except:
                            self.logger.error("Recovery failed, stopping bulk submission")
                            break
            
            # Final summary
            self.logger.info("\n" + "="*60)
            self.logger.info("BULK SUBMISSION SUMMARY")
            self.logger.info("="*60)
            self.logger.info(f"Total Attempted:  {total_submissions}")
            self.logger.info(f"Successful:       {successful_submissions}")
            self.logger.info(f"Failed:           {failed_submissions}")
            self.logger.info(f"Success Rate:     {(successful_submissions/total_submissions*100):.1f}%")
            self.logger.info("="*60 + "\n")
            
            return successful_submissions == total_submissions
                
        except Exception as e:
            self.logger.error(f"\n{'='*60}")
            self.logger.error(f"✗ AUTOMATION FAILED: {str(e)}")
            self.logger.error(f"{'='*60}\n")
            return False
        finally:
            if config.CLOSE_BROWSER_ON_COMPLETION:
                time.sleep(3)
                self.close()
            else:
                self.logger.info("\n⚠️  Browser left open for inspection (CLOSE_BROWSER_ON_COMPLETION=False)")
                self.logger.info("Close manually when done.\n")
    
    def close(self):
        """Close the browser"""
        if self.driver:
            try:
                self.driver.quit()
                self.logger.info("Browser closed")
            except Exception as e:
                self.logger.error(f"Error closing browser: {str(e)}")


def submit_form_worker(thread_id, data, headless=False):
    """
    Worker function for multithreading
    Each thread creates its own browser session, submits the form, and closes
    """
    automation = None
    try:
        # Create automation instance for this thread
        automation = GoogleFormsAutomation(headless=headless, thread_id=thread_id)
        
        # Setup browser for this thread
        automation.setup_browser()
        
        # Load form
        automation.load_form()
        
        # Submit the form
        success = automation.run_single(data)
        
        # Close browser immediately after submission
        automation.close()
        
        return {
            'thread_id': thread_id,
            'success': success,
            'data': data
        }
        
    except Exception as e:
        print(f"Thread {thread_id} error: {str(e)}")
        if automation:
            automation.close()
        return {
            'thread_id': thread_id,
            'success': False,
            'data': data,
            'error': str(e)
        }


def run_multithreaded_submission(data_list, num_threads=8, headless=False):
    """
    Run form submissions using multiple threads
    Each thread opens its own browser, submits a form, and closes
    
    Args:
        data_list: List of data dictionaries for form submission
        num_threads: Number of concurrent threads (default: 8)
        headless: Whether to run browsers in headless mode
    
    Returns:
        Dictionary with success count and results
    """
    print("\n" + "="*60)
    print(f"STARTING MULTITHREADED SUBMISSION")
    print(f"Total Forms: {len(data_list)}")
    print(f"Concurrent Threads: {num_threads}")
    print(f"Headless Mode: {headless}")
    print("="*60 + "\n")
    
    successful_submissions = 0
    failed_submissions = 0
    results = []
    
    start_time = time.time()
    
    # Use ThreadPoolExecutor for better thread management
    with ThreadPoolExecutor(max_workers=num_threads) as executor:
        # Submit all tasks
        future_to_data = {
            executor.submit(submit_form_worker, i+1, data, headless): (i+1, data) 
            for i, data in enumerate(data_list)
        }
        
        # Process completed tasks as they finish
        completed = 0
        for future in as_completed(future_to_data):
            completed += 1
            thread_id, data = future_to_data[future]
            
            try:
                result = future.result()
                results.append(result)
                
                if result['success']:
                    successful_submissions += 1
                    print(f"✓ [{completed}/{len(data_list)}] Thread {result['thread_id']} - SUCCESS - {result['data']['first_name']} {result['data']['last_name']}")
                else:
                    failed_submissions += 1
                    error_msg = result.get('error', 'Unknown error')
                    print(f"✗ [{completed}/{len(data_list)}] Thread {result['thread_id']} - FAILED - {result['data']['first_name']} {result['data']['last_name']} - {error_msg}")
                    
            except Exception as e:
                failed_submissions += 1
                print(f"✗ [{completed}/{len(data_list)}] Thread {thread_id} - EXCEPTION - {str(e)}")
    
    end_time = time.time()
    total_time = end_time - start_time
    
    # Final summary
    print("\n" + "="*60)
    print("MULTITHREADED SUBMISSION SUMMARY")
    print("="*60)
    print(f"Total Forms:      {len(data_list)}")
    print(f"Successful:       {successful_submissions}")
    print(f"Failed:           {failed_submissions}")
    print(f"Success Rate:     {(successful_submissions/len(data_list)*100):.1f}%")
    print(f"Total Time:       {total_time:.2f} seconds")
    print(f"Avg Time/Form:    {(total_time/len(data_list)):.2f} seconds")
    print("="*60 + "\n")
    
    return {
        'total': len(data_list),
        'successful': successful_submissions,
        'failed': failed_submissions,
        'results': results,
        'total_time': total_time
    }


def main():
    """Main function"""
    print("\n" + "="*60)
    print("BEACONS OF HOPE VOTING - GOOGLE FORMS AUTOMATION")
    print("="*60 + "\n")
    
    # Ask user for submission mode
    print("Select submission mode:")
    print("1. Single submission (test)")
    print("2. Bulk submission - Sequential (100 forms, one at a time)")
    print("3. Bulk submission - Multithreaded (100 forms, parallel)")
    print("4. Custom bulk submission - Sequential (specify count)")
    print("5. Custom bulk submission - Multithreaded (specify count)")
    print("6. Load from CSV file - Sequential")
    print("7. Load from CSV file - Multithreaded")
    
    choice = input("\nEnter your choice (1-7): ").strip()
    
    data_list = []
    use_multithreading = False
    num_threads = 8  # Default number of threads
    
    if choice == '1':
        # Single submission
        print("\n✓ Single submission mode selected")
        data_list = [config.MANUAL_DATA]
    
    elif choice == '2':
        # Bulk submission - Sequential
        print(f"\n✓ Bulk submission mode selected - SEQUENTIAL ({config.NUMBER_OF_SUBMISSIONS} forms)")
        print("Generating random data...")
        
        from data_generator import generate_bulk_data
        data_list = generate_bulk_data(config.NUMBER_OF_SUBMISSIONS)
        
        print(f"✓ Generated {len(data_list)} unique entries")
        
        # Ask for confirmation
        confirm = input(f"\nProceed with {len(data_list)} submissions? (yes/no): ").strip().lower()
        if confirm not in ['yes', 'y']:
            print("Cancelled by user")
            return
    
    elif choice == '3':
        # Bulk submission - Multithreaded
        print(f"\n✓ Bulk submission mode selected - MULTITHREADED ({config.NUMBER_OF_SUBMISSIONS} forms)")
        print("Generating random data...")
        
        from data_generator import generate_bulk_data
        data_list = generate_bulk_data(config.NUMBER_OF_SUBMISSIONS)
        
        print(f"✓ Generated {len(data_list)} unique entries")
        
        # Ask for number of threads
        threads_input = input("\nEnter number of concurrent threads (default 8, max 10): ").strip()
        if threads_input:
            try:
                num_threads = int(threads_input)
                if num_threads < 1 or num_threads > 10:
                    print("Invalid thread count, using default (8)")
                    num_threads = 8
            except ValueError:
                print("Invalid input, using default (8)")
                num_threads = 8
        
        use_multithreading = True
        
        # Ask for confirmation
        confirm = input(f"\nProceed with {len(data_list)} submissions using {num_threads} threads? (yes/no): ").strip().lower()
        if confirm not in ['yes', 'y']:
            print("Cancelled by user")
            return
    
    elif choice == '4':
        # Custom count - Sequential
        try:
            count = int(input("\nEnter number of submissions: ").strip())
            if count < 1 or count > 1000:
                print("Error: Count must be between 1 and 1000")
                return
            
            print(f"\n✓ Custom bulk submission mode selected - SEQUENTIAL ({count} forms)")
            print("Generating random data...")
            
            from data_generator import generate_bulk_data
            data_list = generate_bulk_data(count)
            
            print(f"✓ Generated {len(data_list)} unique entries")
            
            # Ask for confirmation
            confirm = input(f"\nProceed with {len(data_list)} submissions? (yes/no): ").strip().lower()
            if confirm not in ['yes', 'y']:
                print("Cancelled by user")
                return
        except ValueError:
            print("Error: Invalid number")
            return
    
    elif choice == '5':
        # Custom count - Multithreaded
        try:
            count = int(input("\nEnter number of submissions: ").strip())
            if count < 1 or count > 1000:
                print("Error: Count must be between 1 and 1000")
                return
            
            print(f"\n✓ Custom bulk submission mode selected - MULTITHREADED ({count} forms)")
            print("Generating random data...")
            
            from data_generator import generate_bulk_data
            data_list = generate_bulk_data(count)
            
            print(f"✓ Generated {len(data_list)} unique entries")
            
            # Ask for number of threads
            threads_input = input("\nEnter number of concurrent threads (default 5, max 10): ").strip()
            if threads_input:
                try:
                    num_threads = int(threads_input)
                    if num_threads < 1 or num_threads > 10:
                        print("Invalid thread count, using default (5)")
                        num_threads = 5
                except ValueError:
                    print("Invalid input, using default (5)")
                    num_threads = 5
            
            use_multithreading = True
            
            # Ask for confirmation
            confirm = input(f"\nProceed with {len(data_list)} submissions using {num_threads} threads? (yes/no): ").strip().lower()
            if confirm not in ['yes', 'y']:
                print("Cancelled by user")
                return
        except ValueError:
            print("Error: Invalid number")
            return
    
    elif choice == '6':
        # Load from CSV - Sequential
        csv_file = input("\nEnter CSV file path: ").strip()
        
        try:
            import csv
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                data_list = list(reader)
            
            print(f"✓ Loaded {len(data_list)} entries from {csv_file}")
            
            # Ask for confirmation
            confirm = input(f"\nProceed with {len(data_list)} submissions? (yes/no): ").strip().lower()
            if confirm not in ['yes', 'y']:
                print("Cancelled by user")
                return
        except FileNotFoundError:
            print(f"Error: File '{csv_file}' not found")
            return
        except Exception as e:
            print(f"Error loading CSV: {str(e)}")
            return
    
    elif choice == '7':
        # Load from CSV - Multithreaded
        csv_file = input("\nEnter CSV file path: ").strip()
        
        try:
            import csv
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                data_list = list(reader)
            
            print(f"✓ Loaded {len(data_list)} entries from {csv_file}")
            
            # Ask for number of threads
            threads_input = input("\nEnter number of concurrent threads (default 8, max 10): ").strip()
            if threads_input:
                try:
                    num_threads = int(threads_input)
                    if num_threads < 1 or num_threads > 10:
                        print("Invalid thread count, using default (8)")
                        num_threads = 8
                except ValueError:
                    print("Invalid input, using default (8)")
                    num_threads = 8
            
            use_multithreading = True
            
            # Ask for confirmation
            confirm = input(f"\nProceed with {len(data_list)} submissions using {num_threads} threads? (yes/no): ").strip().lower()
            if confirm not in ['yes', 'y']:
                print("Cancelled by user")
                return
        except FileNotFoundError:
            print(f"Error: File '{csv_file}' not found")
            return
        except Exception as e:
            print(f"Error loading CSV: {str(e)}")
            return
    
    else:
        print("Invalid choice")
        return
    
    # Ask for headless mode
    headless_input = input("\nRun in headless mode (no browser window)? (yes/no, default: no): ").strip().lower()
    headless = headless_input in ['yes', 'y']
    
    try:
        if use_multithreading:
            # Run with multithreading
            print(f"\nStarting multithreaded automation with {len(data_list)} submission(s)...")
            print(f"Using {num_threads} concurrent threads")
            print("Press Ctrl+C to stop at any time\n")
            
            result = run_multithreaded_submission(data_list, num_threads=num_threads, headless=headless)
            
            if result['successful'] == result['total']:
                print("\n✓ All submissions completed successfully!")
            elif result['successful'] > 0:
                print(f"\n⚠️  Partial success: {result['successful']}/{result['total']} submissions completed")
            else:
                print("\n✗ All submissions failed!")
            
            print("Check logs/automation.log for details")
            print("Check screenshots/ folder for screenshots\n")
            
        else:
            # Run sequentially (original method)
            automation = GoogleFormsAutomation(headless=headless)
            
            print(f"\nStarting sequential automation with {len(data_list)} submission(s)...")
            print("Press Ctrl+C to stop at any time\n")
            
            success = automation.run(data_list)
            
            if success:
                print("\n✓ Automation completed successfully!")
                print("Check logs/automation.log for details")
                print("Check screenshots/ folder for screenshots\n")
            else:
                print("\n⚠️  Automation completed with some failures")
                print("Check logs/automation.log for error details")
                print("Check screenshots/ folder for error screenshots\n")
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Automation interrupted by user")
        print("Partial results may be available in logs/automation.log\n")
    except Exception as e:
        print(f"\n✗ Fatal error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
