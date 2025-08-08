#Created by Syaidinsem, IT Intern (March - August 2025)

import pandas as pd
from tkinter import Tk, filedialog, messagebox
from datetime import date
import os
from sys import platform

# 🪟 Let user choose a folder
Tk().withdraw()
input_dir = filedialog.askdirectory(title="Select Folder with Lead CSV Files")

if not input_dir:
    print("❌ No folder selected. Exiting.")
    exit()

# 📂 Get all .csv files in the folder
csv_files = [f for f in os.listdir(input_dir) if f.endswith(".csv")]

if not csv_files:
    messagebox.showwarning("No CSV Files", "No CSV files found in the selected folder.")
    exit()

# 📅 Set today's date in cross-platform format
try:
    if platform.startswith("win"):
        upload_date = date.today().strftime('%#d/%#m/%Y')
    else:
        upload_date = date.today().strftime('%-d/%-m/%Y')
except:
    upload_date = date.today().strftime('%d/%m/%Y')  # Fallback

# 🔁 Process each file
for filename in csv_files:
    try:
        input_path = os.path.join(input_dir, filename)
        output_path = os.path.join(input_dir, f"{os.path.splitext(filename)[0]}_cleaned.csv")

        # Load data
        df = pd.read_csv(input_path, encoding='utf-16', sep='\t')
        df.columns = df.columns.str.strip()
        df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)

        # Cleaned DataFrame
        # 🛡️ Defensive creation with guaranteed upload_date
        clean_df = pd.DataFrame({
            'record_id': ["" for _ in range(len(df))],
            'upload_date': [upload_date for _ in range(len(df))]
        })

        clean_df['region'] = df['campaign_name'].str.split('|').str[0].str.strip().str.title()
        
        # Correct shorthand or inconsistent region names
        region_map = {
            'Jb': 'Johor'
        }
        clean_df['region'] = clean_df['region'].replace(region_map)

        clean_df['applied_date'] = pd.to_datetime(df['created_time']).dt.strftime('%#d/%#m/%Y') if platform.startswith("win") else pd.to_datetime(df['created_time']).dt.strftime('%-d/%-m/%Y')

        # Map platform codes
        platform_map = {
            'fb': 'Facebook',
            'ig': 'Instagram'
        }
        clean_df['source_platform'] = df['platform'].map(platform_map).fillna('Unknown')

        clean_df['applicant_name'] = df['full_name']
        clean_df['ads_role'] = "Brand Ambassador"

        # 🔁 clean_role is always "F2F Fundraiser"
        clean_df['clean_role'] = "F2F Fundraiser"

        clean_df['hunt'] = ""

        def normalize_phone(raw):
            if pd.isna(raw):
                return ""
            raw = raw.replace("p:", "").replace(" ", "").strip()
            if raw.startswith("+60"):
                return "'" + raw[1:]
            elif raw.startswith("0"):
                return "'60" + raw[1:]
            elif raw.startswith("60"):
                return "'" + raw
            return "'" + raw


        clean_df['phone_number'] = df['phone_number'].apply(normalize_phone)
        clean_df['applied_email'] = df['email']
        clean_df['omni_platform'] = "Contactspace"

        # Save cleaned file
        clean_df.to_csv(output_path, index=False)
        print(f"✅ Cleaned: {filename} → {os.path.basename(output_path)}")

    except Exception as e:
        print(f"❌ Error processing {filename}: {e}")

# 🎉 Done
messagebox.showinfo("Batch Complete", f"✅ {len(csv_files)} file(s) cleaned and saved in:\n{input_dir}")
