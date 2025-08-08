# Facebook & Instagram Lead Cleaner

This Python tool batch-processes raw Facebook and Instagram lead CSV files and transforms them into a clean, standardized format for uploading into platforms like Contactspace.

---

## 📌 Features

✅ Supports both **Facebook** (`fb`) and **Instagram** (`ig`) platforms  
✅ Batch processes all `.csv` files in a selected folder  
✅ Normalizes phone numbers (e.g. `p:+60169400065` → `'60169400065`)  
✅ Automatically inserts:
- `upload_date` (today's date)
- Fixed roles like "Brand Ambassador" or "F2F Fundraiser"
- Cleaned source platform names  
✅ Outputs a new `_cleaned.csv` file for every input

--
## 🚀 How to Use

1. **Install Requirements**
   No external libraries needed beyond Python’s standard libraries and `pandas`.

2. **Run the Script**
   ```bash
   python batch_fb_ig_cleaner.py
