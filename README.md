# 🍛 Government School Lunch Attendance System

A Streamlit-based web application for managing Government School Lunch Attendance with bilingual (English & Tamil) support.

---

## ✨ Features

- 🌐 English & Tamil language support
- 🏫 School Information
- 📅 Academic Year Selection
- 📆 Month Selection
- 🎓 June School Reopening Day
- 🚫 Automatically removes Sundays
- 📅 Automatically removes Tamil Nadu Government Holidays (CSV-based)
- ☑️ Working Saturday Selection
- 📝 Daily Attendance Entry
- 📋 Fill All Working Days
- ✏️ Update Selected Day
- 📊 Attendance Register
- 📈 Automatic Total Calculation
- 📅 Total Working Days
- 📥 Export Attendance to Excel
- 📱 Responsive Streamlit Interface

---

## 📂 Project Structure

```
Government_School_Lunch_Attendance/
│
├── app.py
├── excel_export.py
├── tn_holidays.py
├── translations.py
├── tn_holidays.csv
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Government_School_Lunch_Attendance.git
```

Move into the project folder:

```bash
cd Government_School_Lunch_Attendance
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## 🌐 Languages Supported

- 🇬🇧 English
- 🇮🇳 தமிழ் (Tamil)

---

## 📅 Holiday Management

The application reads Tamil Nadu Government holidays from:

```
tn_holidays.csv
```

To update holidays:

1. Open `tn_holidays.csv`
2. Add or edit holiday dates
3. Save the file
4. Restart the application

No code changes are required.

---

## 📊 Excel Report

The exported Excel report includes:

- School Name
- Academic Year
- Month
- Total Working Days
- Daily Attendance Register
- Grand Total
- Language-based headings (English or Tamil)

---

## 🛠 Technologies Used

- Python
- Streamlit
- Pandas
- OpenPyXL

---

## 👨‍💻 Developed By

**Kavin G**

BE Computer Science & Engineering

Government School Lunch Attendance System – Version 2.0