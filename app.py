import streamlit as st
import pandas as pd
import calendar
from datetime import date, datetime

from tn_holidays import get_holidays
from excel_export import export_to_excel
from translations import TEXT, MONTHS, DAYS
from pdf_export import export_to_pdf
# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="Government School Lunch Attendance",
    page_icon="🍛",
    layout="wide"
)

# ---------------------------------------------------
# Language Selection
# ---------------------------------------------------

language = st.selectbox(
    "🌐 Language / மொழி",
    ["English", "தமிழ்"]
)

t = TEXT[language]

st.title(t["title"])

# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------

# ---------------------------------------------------
# School Information
# ---------------------------------------------------

st.subheader(t["school_info"])

school_name = st.text_input(
    t["school_name"],
    value="Government Higher Secondary School"
)

col1, col2 = st.columns(2)

with col1:
    year = st.selectbox(
        t["year"],
        list(range(2024, 2036)),
        index=2
    )

with col2:
    month = st.selectbox(
        t["month"],
        list(range(1, 13)),
        format_func=lambda x: MONTHS[language][x]
    )
# ---------------------------------------------------
# June Reopening
# ---------------------------------------------------

school_reopen_day = 1

if month == 6:

    school_reopen_day = st.number_input(
        t["reopen"],
        min_value=1,
        max_value=30,
        value=2,
        step=1
    )

# ---------------------------------------------------
# Generate Working Days
# ---------------------------------------------------

month_days = calendar.monthrange(year, month)[1]

holidays = get_holidays(year)

working_days = []

for day in range(1, month_days + 1):

    if month == 6 and day < school_reopen_day:
        continue

    current_date = date(year, month, day)

    # Sunday
    if current_date.weekday() == 6:
        continue

    # Government Holiday
    if current_date in holidays:
        continue

    working_days.append(current_date)

# ---------------------------------------------------
# Working Saturdays
# ---------------------------------------------------

st.subheader(t["working_sat"])

selected_saturdays = []

saturdays = [
    d for d in working_days
    if d.weekday() == 5
]

if len(saturdays):

    cols = st.columns(4)

    for i, sat in enumerate(saturdays):

        with cols[i % 4]:

            if st.checkbox(
                sat.strftime("%d-%m-%Y"),
                value=True
            ):
                selected_saturdays.append(sat)

final_days = []

for d in working_days:

    if d.weekday() == 5:

        if d in selected_saturdays:
            final_days.append(d)

    else:
        final_days.append(d)

# ---------------------------------------------------
# Total Working Days
# ---------------------------------------------------

total_working_days = len(final_days)

st.success(
    f"{t['working_days']} : {total_working_days}"
)
# ---------------------------------------------------
# Create Attendance Data
# ---------------------------------------------------



# ---------------------------------------------------
# Attendance Register
# ---------------------------------------------------

attendance_data = []

for i, d in enumerate(final_days, start=1):

    attendance_data.append(
        {
            "S.No": i,
            "Date": d.strftime("%d-%m-%Y"),
            "Day": DAYS[language][d.strftime("%A")],
            "SC": 0,
            "OBC": 0,
        }
    )

attendance_df = pd.DataFrame(attendance_data)

if "attendance" not in st.session_state:
    st.session_state.attendance = attendance_df.copy()

# Reset when month changes
if len(st.session_state.attendance) != len(attendance_df):
    st.session_state.attendance = attendance_df.copy()

st.subheader(t["attendance"])

dates = st.session_state.attendance["Date"].tolist()

selected_date = st.selectbox(
    t["select_date"],
    dates
)

selected_index = dates.index(selected_date)

col1, col2 = st.columns(2)

with col1:

    sc = st.number_input(
        t["sc"],
        min_value=0,
        value=int(
            st.session_state.attendance.loc[selected_index, "SC"]
        ),
        step=1
    )

with col2:

    obc = st.number_input(
        t["obc"],
        min_value=0,
        value=int(
            st.session_state.attendance.loc[selected_index, "OBC"]
        ),
        step=1
    )


# ---------------------------------------------------
# Buttons
# ---------------------------------------------------

col1, col2 = st.columns(2)

with col1:

    if st.button(t["fill"], use_container_width=True):

        st.session_state.attendance["SC"] = sc
        st.session_state.attendance["OBC"] = obc

        st.success(
    "அனைத்து வேலை நாட்களுக்கும் வருகை பதிவு செய்யப்பட்டது."
    if language == "தமிழ்"
    else "Attendance copied to all working days."
)

with col2:

    if st.button(t["update"], use_container_width=True):

        st.session_state.attendance.loc[selected_index, "SC"] = sc
        st.session_state.attendance.loc[selected_index, "OBC"] = obc

        st.success(
    f"{selected_date} வருகை புதுப்பிக்கப்பட்டது."
    if language == "தமிழ்"
    else f"Attendance updated for {selected_date}."
)
# ---------------------------------------------------
# Attendance Register
# ---------------------------------------------------

display_df = st.session_state.attendance.copy()

display_df["Day"] = [
    DAYS[language][datetime.strptime(d, "%d-%m-%Y").strftime("%A")]
    for d in display_df["Date"]
]

display_df["Total"] = (
    display_df["SC"].astype(int)
    + display_df["OBC"].astype(int)
)

st.subheader(t["register"])

table_df = display_df.rename(columns={

    "S.No": "வரிசை எண்" if language=="தமிழ்" else "S.No",

    "Date": "தேதி" if language=="தமிழ்" else "Date",

    "Day": "கிழமை" if language=="தமிழ்" else "Day",

    "SC": t["sc"],

    "OBC": t["obc"],

    "Total": "மொத்தம்" if language=="தமிழ்" else "Total"

})

st.dataframe(
    table_df,
    width="stretch",
    hide_index=True
)

# ---------------------------------------------------
# Grand Total
# ---------------------------------------------------

total_sc = int(display_df["SC"].sum())
total_obc = int(display_df["OBC"].sum())
grand_total = int(display_df["Total"].sum())

st.subheader(t["grand"])

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(t["sc_total"], total_sc)

with col2:
    st.metric(t["obc_total"], total_obc)

with col3:
    st.metric(t["grand_total"], grand_total)

# ---------------------------------------------------
# Export
# ---------------------------------------------------

st.subheader(t["export"])

export_type = st.radio(

    "வடிவத்தை தேர்வு செய்க" if language=="தமிழ்" else "Select Format",

    ["Excel", "PDF"],

    horizontal=True

)

if export_type == "Excel":

    excel_data = export_to_excel(

        school_name=school_name,

        year=year,

        month=MONTHS[language][month],

        total_working_days=total_working_days,

        attendance_df=display_df,

        language=language

    )

    st.download_button(

        "📥 Excel பதிவிறக்கு" if language=="தமிழ்" else "📥 Download Excel",

        excel_data,

        file_name=f"{school_name}_{MONTHS[language][month]}_{year}.xlsx",

        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

    )

else:

    pdf_data = export_to_pdf(

        school_name=school_name,

        year=year,

        month=MONTHS[language][month],

        total_working_days=total_working_days,

        attendance_df=display_df,

        language=language

    )

    st.download_button(

        "📄 PDF பதிவிறக்கு" if language=="தமிழ்" else "📄 Download PDF",

        pdf_data,

        file_name=f"{school_name}_{MONTHS[language][month]}_{year}.pdf",

        mime="application/pdf"

    )

# ---------------------------------------------------
# Footer
# ---------------------------------------------------

# ---------------------------------------------------
# Footer
# ---------------------------------------------------

st.markdown("---")

st.markdown(
    f"""
    <div style="
        text-align:center;
        padding:15px;
        color:gray;
        font-size:14px;">
        🍛 <b>{t["footer"]}</b><br>
        <small>© 2026 | Version 2.0 | Developed by Kavin G</small>
    </div>
    """,
    unsafe_allow_html=True
)