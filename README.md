# 🤖 Selenium Python Automation Practice

A hands-on Selenium automation project built with Python covering all core web element interactions and testing patterns used in real-world QA automation.

---

## 🛠️ Tech Stack

- **Python 3.x**
- **Selenium 4.x**
- **Pytest**
- **Page Object Model (POM)**
- **WebDriver Manager**

---

## 📁 Project Structure

```
selenium-python-practice/
│
├── conftest.py              # Shared fixtures (browser setup/teardown)
├── pytest.ini               # Pytest configuration
│
├── pages/                   # Page Object Classes
│   ├── base_page.py
│   ├── login_page.py
│   └── home_page.py
│
├── tests/                   # Test Files
│   ├── test_login.py
│   ├── test_checkbox.py
│   ├── test_dropdown.py
│   └── test_alerts.py
│
└── requirements.txt
```

---

## ✅ What's Covered

| Topic | Status |
|-------|--------|
| Browser open & close | ✅ |
| Implicit & Explicit Waits | ✅ |
| Input fields & Forms | ✅ |
| Checkboxes & Radio buttons | ✅ |
| Dropdowns (Select) | ✅ |
| Alerts & Popups | ✅ |
| Window & Tab handling | ✅ |
| iFrames | ✅ |
| File Upload | ✅ |
| Page Object Model (POM) | ✅ |
| Pytest Fixtures | ✅ |
| Parametrize & Markers | ✅ |

---

## ⚙️ Setup & Run

**1. Clone the repo**
```bash
git clone https://github.com/ashvinkamliya-debug/selenium-python-practice.git
cd selenium-python-practice
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run all tests**
```bash
pytest
```

**4. Run with HTML report**
```bash
pytest --html=report.html -v
```

**5. Run only smoke tests**
```bash
pytest -m smoke -v
```

---

## 🌐 Practice Website Used

[The Internet - Herokuapp](https://the-internet.herokuapp.com) — A free website built specifically for Selenium practice.

---

## 👤 Author

**Ashvin Kamliya**  
🔗 [LinkedIn](https://www.linkedin.com/in/) | [GitHub](https://github.com/ashvinkamliya-debug)
