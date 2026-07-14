from openpyxl import Workbook


def export_excel(df, filename):

    wb = Workbook()

    ws = wb.active

    ws.title = "Lead Research"

    ws.append(df.columns.tolist())

    for row in df.values.tolist():
        ws.append(row)

    wb.save(filename)