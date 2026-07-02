# 🍛 Government School Lunch Attendance System

A **Streamlit-based web application** for managing Government School Lunch Attendance with bilingual (**English & Tamil**) support. The application automatically calculates working days, excludes Sundays and Tamil Nadu Government holidays, records daily attendance, and generates professional Excel and PDF reports.

---

# ✨ Features

- 🌐 English & Tamil Language Support
- 📅 Automatic Working Day Calculation
- 🚫 Automatically Excludes Sundays
- 🎉 Automatically Removes Tamil Nadu Government Holidays
- ✅ Select Working Saturdays
- 🍛 Daily Lunch Attendance Entry
- 📊 Automatic SC, OBC & Total Calculation
- 📈 Grand Total Calculation
- 📥 Export Attendance to Excel (.xlsx)
- 📄 Export Attendance to PDF (.pdf)
- 📱 Mobile & Desktop Friendly
- 🎨 Professional Report Layout
- 🔄 Dynamic Language Switching

---

# 📂 Project Structure

```
Government_School_Lunch_Attendance_System/

│── app.py
│── excel_export.py
│── pdf_export.py
│── tn_holidays.py
│── translations.py
│── tn_holidays.csv
│── requirements.txt
│── README.md
│── .gitignore
│── NotoSansTamil-VariableFont_wdth,wght.ttf
```

---

# 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Kavin-G/Government_School_Lunch_Attendance_System-2.git
```

### 2. Move into the Project Folder

```bash
cd Government_School_Lunch_Attendance_System-2
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

---

# 🌐 Supported Languages

- 🇬🇧 English
- 🇮🇳 தமிழ் (Tamil)

---

# 📅 Holiday Management

The application automatically reads Tamil Nadu Government holidays from:

```
tn_holidays.csv
```

To update holidays:

1. Open `tn_holidays.csv`
2. Add or modify holiday dates.
3. Save the file.
4. Restart the application.

No code changes are required.

---

# 📊 Excel Report

The exported Excel report includes:

- School Name
- Academic Year
- Month
- Total Working Days
- Daily Attendance Register
- SC Total
- OBC Total
- Grand Total
- English/Tamil Headings

---

# 📄 PDF Report

The exported PDF report includes:

- School Name
- Academic Year
- Month
- Total Working Days
- Daily Attendance Register
- SC Total
- OBC Total
- Grand Total
- English & Tamil Support

---

# 🛠 Technologies Used

- Python
- Streamlit
- Pandas
- OpenPyXL
- ReportLab
- Git
- GitHub

---

# 📷 Screenshots

Add screenshots of your application here.

### English Version

*(Add Screenshot)*

### Tamil Version

*(Add Screenshot)*

### Excel Report

*(Add Screenshot)*

### PDF Report

*(Add Screenshot)*

---

# 🚀 Future Enhancements

- SQLite Database Integration
- Login System
- Admin Dashboard
- Monthly Attendance Reports
- Analytics Dashboard
- Cloud Database
- Student Master Management
- Print Reports

---

# 👨‍💻 Developer

**Kavin G**

BE Computer Science & Engineering

Government School Lunch Attendance System

Version **2.0**

---

# 📄 License

This project is developed for **educational and learning purposes**.

Feel free to use and modify it for educational projects.