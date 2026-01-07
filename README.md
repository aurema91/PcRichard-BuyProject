
---

# 🧪 Test Automation Project with Selenium and Pytest

## 📌 Project Description

This project focuses on functional test automation for an **e-commerce platform offering electronic products and home appliances**.
The scope of the tests was **strictly limited to the product comparison feature**, validating that the relevant elements are correctly displayed during the comparison flow.

The main objective of this project is to demonstrate the use of **Selenium WebDriver** together with **Pytest**, applying the **Page Object Model (POM)** pattern to ensure clean, reusable, and maintainable code.

---

## 🛠️ Technologies Used

* **Language:** Python 3.13
* **Testing Framework:** Pytest 9.0.2
* **Web Automation:** Selenium 4.39.0
* **Browser:** Google Chrome (latest available version)
* **Driver:** ChromeDriver compatible with the browser version

---

## 📂 Project Structure

The project is divided into three main files:

```text
├── Locators.py
├── methods.py
└── main.py
```

### 📄 File Descriptions

* **Locators.py**
  Contains all web element locators used in the tests (IDs, XPaths, CSS Selectors, etc.).

* **methods.py**
  Includes the methods that interact with the web interface, such as actions, validations, and element visibility checks.

* **main.py**
  The main test file where test cases are implemented using Pytest and assertions are performed.

---

## ✅ Test Scope

* Verification of the **product comparison functionality**
* Validation of the correct display of prices and related elements
* Use of **explicit waits** to ensure test stability

> 🔒 Note: The website name and URL tested in this project were intentionally omitted.

---

## ▶️ Test Execution

1. Install the required dependencies:

   ```bash
   pip install pytest selenium
   ```

2. Run the tests from the project root:

   ```bash
   pytest main.py
   ```

---


