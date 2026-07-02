from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


def export_to_pdf(
    school_name,
    year,
    month,
    total_working_days,
    attendance_df,
    language="English"
):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer)
    styles = getSampleStyleSheet()

    tamil_available = False
    try:
        pdfmetrics.registerFont(
            TTFont("Tamil", "NotoSansTamil-VariableFont_wdth,wght.ttf")
        )
        tamil_available = True
    except Exception as e:
        print("Tamil font error:", e)

    title_style = styles["Title"]
    normal_style = styles["Normal"]

    if language == "தமிழ்" and tamil_available:
        title_style.fontName = "Tamil"
        normal_style.fontName = "Tamil"
        title = "அரசு பள்ளி மதிய உணவு வருகைப் பதிவு"
        headers = ["வரிசை எண்","தேதி","கிழமை","SC","OBC","மொத்தம்"]
        total_text = "மொத்தம்"
        labels = (
            f"பள்ளியின் பெயர் : {school_name}",
            f"கல்வியாண்டு : {year}",
            f"மாதம் : {month}",
            f"மொத்த வேலை நாட்கள் : {total_working_days}",
        )
    else:
        title = "Government School Lunch Attendance"
        headers = ["S.No","Date","Day","SC","OBC","Total"]
        total_text = "GRAND TOTAL"
        labels = (
            f"School Name : {school_name}",
            f"Academic Year : {year}",
            f"Month : {month}",
            f"Working Days : {total_working_days}",
        )

    elements = [Paragraph(f"<b>{title}</b>", title_style)]
    for txt in labels:
        elements.append(Paragraph(txt, normal_style))
    elements.append(Paragraph("<br/>", normal_style))

    data = [headers]
    total_sc = total_obc = grand_total = 0

    for _, row in attendance_df.iterrows():
        total = int(row["SC"]) + int(row["OBC"])
        total_sc += int(row["SC"])
        total_obc += int(row["OBC"])
        grand_total += total
        data.append([
            row["S.No"],
            row["Date"],
            row["Day"],
            int(row["SC"]),
            int(row["OBC"]),
            total
        ])

    data.append(["", "", total_text, total_sc, total_obc, grand_total])

    font_name = "Tamil" if (language == "தமிழ்" and tamil_available) else "Helvetica"

    table = Table(data)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.darkblue),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), 1, colors.black),
        ("ALIGN", (0,0), (-1,-1), "CENTER"),
        ("BACKGROUND", (0,1), (-1,-2), colors.beige),
        ("BACKGROUND", (0,-1), (-1,-1), colors.lightgreen),
        ("FONTNAME", (0,0), (-1,-1), font_name),
    ]))

    elements.append(table)
    doc.build(elements)

    pdf = buffer.getvalue()
    buffer.close()
    return pdf
