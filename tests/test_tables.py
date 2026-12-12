from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET
import numpy as np
import pandas as pd
import pytest
from exercises.tables import clean_employees,write_simple_xlsx

ROOT=Path(__file__).resolve().parents[1]

def test_cleaning_integrity():
    raw=pd.read_csv(ROOT/'datasets/raw/employees_synthetic.csv')
    before=raw.copy(deep=True)
    result=clean_employees(raw)
    assert len(result)==12 and not result.isna().any().any()
    assert result['Salary'].ge(0).all()
    pd.testing.assert_frame_equal(raw,before)
    pd.testing.assert_frame_equal(clean_employees(result),result)

def test_group_conservation():
    frame=clean_employees(pd.read_csv(ROOT/'datasets/raw/employees_synthetic.csv'))
    group=frame.groupby('Team')['Salary']
    assert group.sum().sum()==pytest.approx(frame['Salary'].sum())
    assert group.size().sum()==len(frame)
    assert np.allclose((frame['Salary']/group.transform('sum')).groupby(frame['Team']).sum(),1)

def test_simple_xlsx_content(tmp_path):
    frame=pd.DataFrame({'name':['A & B','Çığ'],'score':[1.5,2.0],'active':[True,False]})
    path=tmp_path/'sample.xlsx'
    write_simple_xlsx(frame,path)
    with ZipFile(path) as archive:
        assert archive.testzip() is None
        for name in archive.namelist(): ET.fromstring(archive.read(name))
        root=ET.fromstring(archive.read('xl/worksheets/sheet1.xml'))
        rows=root.findall('{*}sheetData/{*}row')
        assert len(rows)==3
        assert rows[1][0].find('{*}is/{*}t').text=='A & B'
        assert rows[1][1].find('{*}v').text=='1.5'
        assert rows[2][0].find('{*}is/{*}t').text=='Çığ'

def test_csv_roundtrip(tmp_path):
    frame=pd.DataFrame({'id':[1,2],'amount':[1.25,2.5]})
    frame.to_csv(tmp_path/'sample.csv',index=False)
    pd.testing.assert_frame_equal(frame,pd.read_csv(tmp_path/'sample.csv'))
