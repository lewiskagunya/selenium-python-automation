Selenium Web Automation Suite
A robust, enterprise-grade test automation suite built with Python and Selenium WebDriver. This project demonstrates best practices in test synchronization, error handling, and performance benchmarking.

🚀 Project Overview
This automation suite is designed to interact with Practice Test Automation. It automates a full user journey—from login to verification—ensuring the stability of the application under test.

🛠 Features
Explicit Synchronization: Utilizes WebDriverWait and Expected Conditions to ensure high-performance, flake-free execution.

Defensive Design: Implements try...finally blocks to guarantee safe browser termination and prevent memory leaks.

Performance Benchmarking: Uses time.perf_counter() to provide sub-millisecond precision for execution time reporting.

Proactive Cleanup: Automatically clears resources upon script completion.

⚙️ Prerequisites
Python 3.x

Selenium Library: Install via terminal:

Bash
pip install selenium
ChromeDriver: Ensure the version matches your installed Chrome browser.

🏃 How to Run
Clone the repository:

Bash
git clone https://github.com/lewiskagunya/selenium-python-automation.git
Update the service path in the script to match your local chromedriver.exe location.

Run the automation:

Bash
python "Web Automation with Selenium.py"
