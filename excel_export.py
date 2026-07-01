from io import BytesIO
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.utils import get_column_letter


def export_to_excel(
    school_name,
    year,
    month,
    total_working_days,
    attendance_df,
    language="English"
):

    wb = Workbook()
    ws = wb.active
    ws.title = "Lunch Attendance"

    # -----------------------------
    # Styles
    # -----------------------------
    title_font = Font(size=16, bold=True)
    header_font = Font(bold=True, color="FFFFFF")

    blue_fill = PatternFill(
        fill_type="solid",
        start_color="1F4E78",
        end_color="1F4E78"
    )

    total_fill = PatternFill(
        fill_type="solid",
        start_color="D9EAD3",
        end_color="D9EAD3"
    )

    thin = Side(style="thin")

    border = Border(
        left=thin,
        right=thin,
        top=thin,
        bottom=thin
    )

    center = Alignment(horizontal="center")

    # -----------------------------
    # Title
    # -----------------------------

    ws.merge_cells("A1:F1")

    if language == "தமிழ்":

        ws["A1"] = "அரசு பள்ளி மதிய உணவு வருகைப் பதிவு"

        ws["A2"] = "பள்ளியின் பெயர்"

        ws["A3"] = "கல்வியாண்டு"

        ws["D3"] = "மாதம்"

        ws["A4"] = "மொத்த வேலை நாட்கள்"

    else:

        ws["A1"] = "Government School Lunch Attendance"

        ws["A2"] = "School Name"

        ws["A3"] = "Academic Year"

        ws["D3"] = "Month"

        ws["A4"] = "Total Working Days"

    # -----------------------------
    # Header
    # -----------------------------

    if language == "தமிழ்":

     headers = [

        "வரிசை எண்",

        "தேதி",

        "கிழமை",

        "SC மாணவர்கள்",

        "OBC மாணவர்கள்",

        "மொத்தம்"

    ]

    else:

     headers = [

        "S.No",

        "Date",

        "Day",

        "SC",

        "OBC",

        "Total"

        ]
    for col, value in enumerate(headers, start=1):

        cell = ws.cell(row=6, column=col)

        cell.value = value
        cell.font = header_font
        cell.fill = blue_fill
        cell.border = border
        cell.alignment = center

    # -----------------------------
    # Attendance Data
    # -----------------------------

    start_row = 7

    total_sc = 0
    total_obc = 0
    grand_total = 0

    for _, row in attendance_df.iterrows():

        total = int(row["SC"]) + int(row["OBC"])

        ws.cell(start_row, 1).value = row["S.No"]
        ws.cell(start_row, 2).value = row["Date"]
        ws.cell(start_row, 3).value = row["Day"]
        ws.cell(start_row, 4).value = int(row["SC"])
        ws.cell(start_row, 5).value = int(row["OBC"])
        ws.cell(start_row, 6).value = total

        for c in range(1, 7):

            cell = ws.cell(start_row, c)

            cell.border = border
            cell.alignment = center

        total_sc += int(row["SC"])
        total_obc += int(row["OBC"])
        grand_total += total

        start_row += 1

    # -----------------------------
    # Grand Total
    # -----------------------------

    if language == "தமிழ்":

         ws.cell(start_row, 3).value = "மொத்தம்"

    else:

        ws.cell(start_row, 3).value = "GRAND TOTAL"

    ws.cell(start_row, 4).value = total_sc
    ws.cell(start_row, 5).value = total_obc
    ws.cell(start_row, 6).value = grand_total

    for c in range(3, 7):

        cell = ws.cell(start_row, c)

        cell.font = header_font
        cell.fill = total_fill
        cell.border = border
        cell.alignment = center

    # -----------------------------
    # Auto Width
    # -----------------------------

    for col in range(1, 7):

        letter = get_column_letter(col)

        max_length = 0

        for cell in ws[letter]:

            if cell.coordinate in ws.merged_cells:
                continue

            if cell.value is not None:
                max_length = max(
                    max_length,
                    len(str(cell.value))
                )

        ws.column_dimensions[letter].width = max_length + 4

    output = BytesIO()

    wb.save(output)

    output.seek(0)

    return output.getvalue()