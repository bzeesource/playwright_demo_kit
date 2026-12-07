# Playwright SauceDemo Workplace Demo Kit

## Paths
- **Working Folder:** `C:\Users\Administrator\Desktop\playwright_demo_kit`
- **Virtual Environment Python:** `C:\Users\Administrator\Desktop\dental_chatbot\venv\Scripts\python.exe`

## Setup (one time, PowerShell)
1. Navigate to the folder:
   ```powershell
   cd C:\Users\Administrator\Desktop\playwright_demo_kit
   ```
2. Install Playwright and Chromium into the virtual environment:
   ```powershell
   & "C:\Users\Administrator\Desktop\dental_chatbot\venv\Scripts\python.exe" -m pip install playwright
   & "C:\Users\Administrator\Desktop\dental_chatbot\venv\Scripts\python.exe" -m playwright install chromium
   ```

## Run
Either use the launcher:
```powershell
.\run_demo.ps1
```
Or run the script directly:
```powershell
& "C:\Users\Administrator\Desktop\dental_chatbot\venv\Scripts\python.exe" demo_saucedemo.py
```

If PowerShell blocks the launcher, allow it for this session first:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Demo Scenarios Covered
1. **Access Control / Negative Login:** `locked_out_user` is rejected with a clear error message.
2. **Happy Path E2E Flow:** `standard_user` logs in, adds a backpack to the cart, and completes checkout.
3. **Form Validation:** Submitting checkout with an empty First Name triggers the required-field error.

## Talking Points
- Tests run in a real browser, visibly (`headless=False`, `slow_mo=300`) so the audience can follow along.
- Built-in `expect()` assertions auto-wait, so there are no manual sleeps.
- Locators use roles, placeholders and `data-test` attributes, which are resilient to UI styling changes.
- Change `headless=False` to `True` to run the same script silently in CI.
