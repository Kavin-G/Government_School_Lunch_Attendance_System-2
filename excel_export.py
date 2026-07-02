from io import BytesIO
from turtle import width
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

    title_font = Font(size=16, bold=True, color="FFFFFF")
    header_font = Font(bold=True, color="FFFFFF")
    bold_font = Font(bold=True)

    blue_fill = PatternFill(fill_type="solid", start_color="1F4E78", end_color="1F4E78")
    green_fill = PatternFill(fill_type="solid", start_color="D9EAD3", end_color="D9EAD3")
    light_fill = PatternFill(fill_type="solid", start_color="EAF4FC", end_color="EAF4FC")

    thin = Side(style="thin")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    center = Alignment(horizontal="center", vertical="center")

    ws.merge_cells("A1:F1")

    if language == "தமிழ்":
        ws["A1"]="அரசு பள்ளி மதிய உணவு வருகைப் பதிவு"
        ws["A2"]="பள்ளியின் பெயர்"; ws["B2"]=school_name
        ws["A3"]="கல்வியாண்டு"; ws["B3"]=year
        ws["D3"]="மாதம்"; ws["E3"]=month
        ws["A4"]="மொத்த வேலை நாட்கள்"; ws["B4"]=total_working_days
        headers = [
            "வரிசை",
            "தேதி",
            "கிழமை",
            "SC",
            "OBC",
            "மொத்தம்"
        ]

        total_label = "மொத்தம்"
    else:
        ws["A1"]="Government School Lunch Attendance"
        ws["A2"]="School Name"; ws["B2"]=school_name
        ws["A3"]="Academic Year"; ws["B3"]=year
        ws["D3"]="Month"; ws["E3"]=month
        ws["A4"]="Total Working Days"; ws["B4"]=total_working_days
        headers=["S.No","Date","Day","SC","OBC","Total"]
        total_label="GRAND TOTAL"

    ws["A1"].font=title_font
    ws["A1"].fill=blue_fill
    ws["A1"].alignment=center
    ws.row_dimensions[1].height=28

    for c in ["A2","A3","A4","D3"]:
        ws[c].font=bold_font
    for c in ["A2","B2","A3","B3","D3","E3","A4","B4"]:
        ws[c].fill=light_fill
        ws[c].border=border
        ws[c].alignment=center

    for col,val in enumerate(headers,1):
        cell=ws.cell(row=6,column=col)
        cell.value=val; cell.font=header_font; cell.fill=blue_fill; cell.border=border; cell.alignment=center

    r=7; sc=obc=grand=0
    for _,row in attendance_df.iterrows():
        total=int(row["SC"])+int(row["OBC"])
        vals=[row["S.No"],row["Date"],row["Day"],int(row["SC"]),int(row["OBC"]),total]
        for i,v in enumerate(vals,1):
            c=ws.cell(r,i); c.value=v; c.border=border; c.alignment=center
        sc+=int(row["SC"]); obc+=int(row["OBC"]); grand+=total; r+=1

    ws.cell(r,3).value=total_label
    ws.cell(r,4).value=sc
    ws.cell(r,5).value=obc
    ws.cell(r,6).value=grand
    for i in range(3,7):
        c=ws.cell(r,i); c.font=header_font; c.fill=green_fill; c.border=border; c.alignment=center

    ws.freeze_panes="A7"

    for col in range(1,7):
        letter=get_column_letter(col)
        width=0
        for cell in ws[letter]:
            if cell.coordinate in ws.merged_cells:
                continue
            if cell.value is not None:
                width=max(width,len(str(cell.value)))
        if language == "தமிழ்":
            ws.column_dimensions[letter].width = width + 6
        else:
            ws.column_dimensions[letter].width =width + 4
    output=BytesIO()
    wb.save(output)
    output.seek(0)
    return output.getvalue()
