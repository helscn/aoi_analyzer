#!/usr/local/bin/python3
# -*- coding: utf-8 -*-

import os
import sys
import json
import csv
import openpyxl 
from datetime import datetime,date,timedelta

SCRIPT_DIR=os.path.dirname(os.path.abspath(__file__))
config={
    "AOI_DATA_PATH":"D:\\aoi_result",
    "REPORT_SAVE_PATH":"D:\\Report"
}

# FONT_RED="\033[0;31;40m"
# FONT_WHITE="\033[0;37;40m"
FONT_RED=""
FONT_WHITE=""


try:
    if os.path.isfile(os.path.join(SCRIPT_DIR,"config.json")):
        config.update(json.load(open(os.path.join(SCRIPT_DIR,"config.json"))))
    else:
        print(f"{FONT_RED}未找到配置文件，生成默认 config.json 配置文件，请确认配置文件中的路径设置！！{FONT_WHITE}")
        with open(os.path.join(SCRIPT_DIR,"config.json"), 'w', encoding='utf-8') as f:
            json.dump(config, f, 
                    ensure_ascii=False,
                    indent=4,
                    sort_keys=True) 
    AOI_DIR=config["AOI_DATA_PATH"]
    SAVE_DIR=config["REPORT_SAVE_PATH"]
    if not os.path.isdir(AOI_DIR):
        print(f"{FONT_RED}背钻AOI数据目录：{AOI_DIR} 不存在，请检查配置文件中路径是否正确！{FONT_WHITE}")
        sys.exit(1)
    os.makedirs(SAVE_DIR, exist_ok=True)
except Exception as e:
    print(f"{FONT_RED}设定保存文件夹路径错误:",str(e),{FONT_WHITE})
    sys.exit(1)

def get_aoi_file(DIR,date1,date2):
    if date1>date2:
        date1,date2=date2,date1
    d=date1
    while d<=date2:
        aoi_date=d.strftime("%Y-%#m-%#d")
        path1=os.path.join(DIR,aoi_date)
        if os.path.isdir(path1):
            for aoi_shift in os.listdir(path1):
                path2=os.path.join(path1,aoi_shift)
                if os.path.isdir(path2):
                    for aoi_pn in os.listdir(path2):
                        path3=os.path.join(path2,aoi_pn)
                        if os.path.isdir(path3):
                            for aoi_lot in os.listdir(path3):
                                path4=os.path.join(path3,aoi_lot)
                                if os.path.isdir(path4):
                                    for aoi_no in os.listdir(path4):
                                        if aoi_no.isdigit():
                                            path5=os.path.join(path4,aoi_no)
                                            if os.path.isdir(path5):
                                                for aoi_side in os.listdir(path5):
                                                    if aoi_side.upper()=="A" or aoi_side.upper()=="B":
                                                        flag=False
                                                        path6=os.path.join(path5,aoi_side,"DefectFile")
                                                        if os.path.isdir(path6):
                                                            for aoi_file in os.listdir(path6):
                                                                if aoi_file.startswith("缺陷数据"):
                                                                    file_path=os.path.join(path6,aoi_file)
                                                                    if os.path.getsize(file_path)>100:  #忽略文件大小小于100字节的空文件
                                                                        flag=True
                                                                        yield file_path,aoi_date,aoi_shift,aoi_pn,aoi_lot,aoi_no,aoi_side
                                                                        break
                                                        if flag==False:
                                                            yield None,aoi_date,aoi_shift,aoi_pn,aoi_lot,aoi_no,aoi_side
        d+=timedelta(days=1)


def read_aoi_file(file_path):
    if file_path.lower().endswith(".xlsx"):
        return read_xlsx_file(file_path)
    elif file_path.lower().endswith(".csv"):
        return read_csv_file(file_path)
    else:
        print(f"{FONT_RED}无法识别的数据文件格式：{file_path}{FONT_WHITE}")
        return {
                    "二维码":"",
                    "偏心":0,
                    "漏背钻":0,
                    "漏通孔":0
                }

def read_csv_file(file_path):
    stat={
        "二维码":"",
        "偏心":0,
        "漏背钻":0,
        "漏通孔":0
    }
    if not os.path.isfile(file_path):
        print(f"{FONT_RED}{file_path} 文件不存在！{FONT_WHITE}")
        return stat
    with open(file_path, 'r', encoding='utf-8') as f:
        csv_reader = csv.DictReader(f)
        for row in csv_reader:
            if "缺陷类型" not in row:
                break
            val=row["缺陷类型"]
            if val in stat.keys():
                stat[val]+=1

            if not stat["二维码"] and "二维码" in row:
                stat["二维码"]=row["二维码"]
    return stat

def read_xlsx_file(file_path):
    stat={
        "二维码":"",
        "偏心":0,
        "漏背钻":0,
        "漏通孔":0
    }
    if not os.path.isfile(file_path):
        print(f"{FONT_RED}{file_path} 文件不存在！{FONT_WHITE}")
        return stat
    wb = openpyxl.load_workbook(filename=file_path, read_only=True)
    ws = wb[wb.sheetnames[0]]

    # 获取数据列对应的列索引
    column=1
    defact_column=None
    matrix_column=None

    while column<=25:
        val=ws.cell(row=1,column=column).value
        if not val:
            break
        elif val=="二维码":
            matrix_column=column-1
        elif val=="缺陷类型":
            defact_column=column-1
            break
        column+=1
    if defact_column==None:
        print(f"{FONT_RED}{file_path} 缺陷文件中没有找到【缺陷类型】数据列！{FONT_WHITE}")
        return stat

    # 获取缺陷数据
    for row in ws.iter_rows(min_row=2,max_col=defact_column+1,values_only=True):
        val=row[defact_column]
        if not val:
            break
        elif val in stat.keys():
            stat[val]+=1

        if not stat["二维码"]  and matrix_column:
            stat["二维码"]=row[matrix_column]

    wb.close()
    return stat

def get_wb_file():
    wb = openpyxl.Workbook()
    ws2 = wb.active
    ws2.title = "明细"
    ws1 = wb.create_sheet("统计", 0)
    headers1 = ['日期','检板面数','偏心不良率','漏背钻不良率','漏通孔不良率','总不良率']
    ws1.append(headers1)
    headers2 = ['日期', '班组', '型号', '批号', '检板编号', '二维码', '面次', '偏心', '漏背钻', '漏通孔']
    ws2.append(headers2)
    return wb,ws1,ws2

    
def save_detail(ws,row,aoi_date,aoi_shift,aoi_pn,aoi_lot,aoi_no,aoi_side,result):
    ws.cell(row=row,column=1,value=datetime.strptime(aoi_date,'%Y-%m-%d'))
    ws.cell(row=row,column=1).number_format = "yyyy/mm/dd"
    ws.cell(row=row,column=2,value=aoi_shift)
    ws.cell(row=row,column=3,value=aoi_pn)
    ws.cell(row=row,column=4,value=aoi_lot)
    ws.cell(row=row,column=5,value=aoi_no)
    ws.cell(row=row,column=6,value=result["二维码"])
    ws.cell(row=row,column=7,value=aoi_side)
    ws.cell(row=row,column=8,value=result["偏心"])
    ws.cell(row=row,column=9,value=result["漏背钻"])
    ws.cell(row=row,column=10,value=result["漏通孔"])


def save_stat(ws,row,aoi_date,total_stat):
    total=total_stat["TOTAL"]
    ws.cell(row=row,column=1,value=datetime.strptime(aoi_date,'%Y-%m-%d'))
    ws.cell(row=row,column=1).number_format = "yyyy/mm/dd"
    ws.cell(row=row,column=2,value=total)
    ws.cell(row=row,column=3,value=total_stat["偏心"]/total)
    ws.cell(row=row,column=3).number_format = '0.00%'
    ws.cell(row=row,column=4,value=total_stat["漏背钻"]/total)
    ws.cell(row=row,column=4).number_format = '0.00%'
    ws.cell(row=row,column=5,value=total_stat["漏通孔"]/total)
    ws.cell(row=row,column=5).number_format = '0.00%'
    ws.cell(row=row,column=6,value=total_stat["NG"]/total)
    ws.cell(row=row,column=6).number_format = '0.00%'


# 获取导数日期范围
try:
    end_date=date.today()
    start_date=end_date-timedelta(days=1)
    start=None
    end=None
    while not start:
        start=input(f"请输入报表导数开始日期（不输入默认为 {start_date.year}.{start_date.month}.{start_date.day}）：")
        if start=="":
            break
        try:
            start=start.replace("-","/")
            start=start.replace(".","/")
            start=start.strip()
            if '/' in start:
                start_date=datetime.strptime(start,"%Y/%m/%d").date()
            elif len(start)==4 and start.isdigit():
                start=f"{end_date.year}{start}"
                start_date=datetime.strptime(start,"%Y%m%d").date()
            elif len(start)==6 and start.isdigit():
                start=f"20{start}"
                start_date=datetime.strptime(start,"%Y%m%d").date()
            elif len(start)==8 and start.isdigit():
                start_date=datetime.strptime(start,"%Y%m%d").date()
            else:
                raise ValueError
        except:
            print(f"输入的日期格式错误，请输入类似 20250801、2025-8-1、2025.8.1、2025/8/1 的日期格式！\r\n")
            start=None

    while not end:
        end=input(f"\r\n请输入报表导数结束日期（不输入默认为 {end_date.year}.{end_date.month}.{end_date.day}）：")
        if end=="":
            break
        try:
            end=end.replace("-","/")
            end=end.replace(".","/")
            end=end.strip()
            if '/' in end:
                end_date=datetime.strptime(end,"%Y/%m/%d").date()
            elif len(end)==4 and end.isdigit():
                end=f"{end_date.year}{end}"
                end_date=datetime.strptime(end,"%Y%m%d").date()
            elif len(end)==6 and end.isdigit():
                end=f"20{end}"
                end_date=datetime.strptime(end,"%Y%m%d").date()
            elif len(end)==8 and end.isdigit():
                end_date=datetime.strptime(end,"%Y%m%d").date()
            else:
                raise ValueError
        except:
            print("输入的日期格式错误，请输入类似 20250801、2025-8-1、2025.8.1、2025/8/1 的日期格式！\r\n")
            end=None

    if start_date>end_date:
        start_date,end_date=end_date,start_date

    # 获取工作簿和工作表
    print(f"\r\n正在读取日期为 {start_date} 至 {end_date} 之间的背钻AOI数据...")
    wb,ws1,ws2=get_wb_file()
    output_filename=f"{start_date.year}{start_date.month:02d}{start_date.day:02d}_{end_date.year}{end_date.month:02d}{end_date.day:02d}_AOI统计.xlsx"

    row1=1
    row2=1
    aoi_date=None
    last_date=None
    current_date=None
    total_stat={
        "TOTAL":0,
        "NG":0,
        "偏心":0,
        "漏背钻":0,
        "漏通孔":0
    }

    for file_path,aoi_date,aoi_shift,aoi_pn,aoi_lot,aoi_no,aoi_side in get_aoi_file(AOI_DIR,start_date,end_date):
        if file_path is None:
            print(f"{FONT_RED}{aoi_date}\\{aoi_shift}\\{aoi_pn}\\{aoi_lot}\\{aoi_no}\\{aoi_side} 中没有找到背钻AOI缺陷数据文件！{FONT_WHITE}")
            continue
        else:
            print(f"正在读取文件：{file_path} ...")
            stat=read_aoi_file(file_path)
        row2+=1
        save_detail(ws2,row2,aoi_date,aoi_shift,aoi_pn,aoi_lot,aoi_no,aoi_side,stat)

        if aoi_date==last_date and last_date!=None:
            flag=False
            for k,v in stat.items():
                if type(v) is int and v>0:
                    if k in total_stat:
                        flag=True
                        total_stat[k]+=1
            if flag:
                total_stat["NG"]+=1
            total_stat["TOTAL"]+=1
        else:
            if total_stat["TOTAL"]>0:
                row1+=1
                save_stat(ws1,row1,last_date,total_stat)
                total_stat={
                    "TOTAL":0,
                    "NG":0,
                    "偏心":0,
                    "漏背钻":0,
                    "漏通孔":0
                }
            flag=False
            for k,v in stat.items():
                if type(v) is int and v>0:
                    if k in total_stat:
                        flag=True
                        total_stat[k]+=1
            if flag:
                total_stat["NG"]+=1
            total_stat["TOTAL"]+=1
            last_date=aoi_date

    if total_stat["TOTAL"]>0:
        row1+=1
        save_stat(ws1,row1,aoi_date,total_stat)

    wb.save(os.path.join(SAVE_DIR,output_filename))
    wb.close()
    print(f"\r\n背钻AOI数据已保存至：{SAVE_DIR}\\{output_filename}\r\n")
    os.startfile(os.path.join(SAVE_DIR,output_filename))
except Exception as e:
    print(f"{FONT_RED}生成背钻AOI数据报表失败：",str(e),FONT_WHITE)

os.system("pause")