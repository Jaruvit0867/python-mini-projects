import json
import csv

#Open/Create file
f_json = open("json-to-csv/input.json", "r")
f_csv = open("json-to-csv/output.csv", "w", newline="")

data = json.load(f_json) #data ของ json
rows = data #แถวทั้งหมดใน csv

f_json.close() #ปิดไฟล์ json

def getFieldNames(rows):
    fieldnames = [] #เก็บ fieldname/ header สำหรับ csv

    for row in rows:
        for key in row:
            if key in fieldnames:
                continue
            fieldnames.append(key)

    return fieldnames

def json_to_csv(rows, f_csv):
    fieldnames = getFieldNames(rows)

    writer = csv.DictWriter(f_csv, fieldnames=fieldnames)
    writer.writeheader()

    for row in rows:
        new_rows = {} #เก็บค่าทั้งหมด + ที่แปลงจาก list,dict เป็น String

        for key in fieldnames:
            value = row.get(key)

            if isinstance(value, (list, dict)): #ตรวจค่าจาก python object (list, dict) เป็น string เพื่อเพื่มใน csv
                value = json.dumps(value) #แปลงค่าเป็น string
                
            new_rows[key] = value #เก็บค่าเข้า dict เพื่อจะเขียนเพิ่มด้วย csv.DictWriter
        
        writer.writerow(new_rows)
    f_csv.close()
    
json_to_csv(rows, f_csv)