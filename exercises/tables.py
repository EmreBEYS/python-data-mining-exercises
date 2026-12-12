"""Özgün veri temizleme ve küçük tablo XLSX yedeği."""
import math
import numbers
from pathlib import Path
from xml.sax.saxutils import escape
from zipfile import ZipFile,ZIP_DEFLATED
import pandas as pd

def clean_employees(frame):
    result=frame.drop_duplicates().copy()
    result['Salary']=pd.to_numeric(result['Salary'],errors='coerce')
    result.loc[result['Salary']<0,'Salary']=float('nan')
    result['Salary']=result['Salary'].fillna(result['Salary'].median())
    result['Team']=result['Team'].fillna('Unknown')
    result['Gender']=result['Gender'].fillna('Unknown')
    result['Senior Management']=result['Senior Management'].astype('boolean').fillna(False)
    result['Start Date']=pd.to_datetime(result['Start Date'],format='%m/%d/%Y')
    return result

def write_simple_xlsx(frame,path):
    """Motor yoksa düz tek sayfalık XLSX üretir; stiller/formüller desteklenmez."""
    main='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
    rows=[]
    records=[list(frame.columns),*frame.itertuples(index=False,name=None)]
    def column_name(index):
        label=''
        while index:
            index,remainder=divmod(index-1,26)
            label=chr(65+remainder)+label
        return label
    for row_index,record in enumerate(records,1):
        cells=[]
        for col_index,value in enumerate(record,1):
            address=f'{column_name(col_index)}{row_index}'
            if pd.isna(value):
                cells.append(f'<c r="{address}"/>')
            elif isinstance(value,bool):
                cells.append(f'<c r="{address}" t="b"><v>{int(value)}</v></c>')
            elif isinstance(value,numbers.Real) and math.isfinite(value):
                cells.append(f'<c r="{address}"><v>{value}</v></c>')
            else:
                cells.append(f'<c r="{address}" t="inlineStr"><is><t xml:space="preserve">{escape(str(value))}</t></is></c>')
        rows.append(f'<row r="{row_index}">'+''.join(cells)+'</row>')
    sheet=f'<worksheet xmlns="{main}"><sheetData>'+''.join(rows)+'</sheetData></worksheet>'
    content_types='<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/></Types>'
    root_rels='<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>'
    workbook=f'<workbook xmlns="{main}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="Results" sheetId="1" r:id="rId1"/></sheets></workbook>'
    book_rels='<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/></Relationships>'
    with ZipFile(Path(path),'w',ZIP_DEFLATED) as archive:
        for name,content in {'[Content_Types].xml':content_types,'_rels/.rels':root_rels,'xl/workbook.xml':workbook,'xl/_rels/workbook.xml.rels':book_rels,'xl/worksheets/sheet1.xml':sheet}.items():
            archive.writestr(name,content.encode('utf-8'))
