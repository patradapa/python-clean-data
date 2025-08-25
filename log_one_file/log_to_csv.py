# สำหรับการทำงานที่มีไฟล์เดียว
# ชุด Code นี้สำหรับการ Clean log ที่เป็น text จาก aws ให้เป็น File CSV Report เลย

import json
import pandas as pd

input_file = 'log.txt'    # เปลี่ยนชื่อไฟล์ของเรา
output_file = 'output2.csv'  # ไฟล์ JSON ที่จะ write

log_entries = [] #กล่องสำหรับไว้เก็บมูลที่แปลงเป็น Json แล้ว
with open(input_file, 'r', encoding='utf-8') as file: #เปิดอ่านไฟล์
    for line in file: #เป็นการ loop แต่ละบรรทัดใน file
        line = line.strip() #ลบ Space ข้างหน้า ข้างหลังออก
        if not line:
            continue  # เป็นการข้ามบรรทัดว่างไปเลย

        try: #ลองทำ code ในส่วน try ก่อน ถ้า Error จะไปทำ except ต่อ
            date_str, json_str = line.split(' ', 1) #เป็นการแยกวันที่ออกจาก Json โดยจะ split ด้วย Space แค่ครั้งแรกครั้งเดียว และนำข้อมูลใส่ในตัวแปร date_str, json_str
            log_data = json.loads(json_str) #เอาตัวแปร json_str มาแปลงเป็น Json 

            #ชุด Code ก้อน If คือการกรองข้อมูลตาม Requirement เช่น "fn"="transactionInCount" และ "profileType"="consumer"
            #ถ้าต้องการแปลงเป็น Json อย่างเดียว โดยไม่ต้องการ Filter ข้อมูล ก็เอา If ออกไปเลย
            if log_data["fn"] == "transactionInCount" and log_data["body"]["data"]["profileType"] == "consumer":
                log_data["logDate"] = date_str #เป็นการเพิ่ม Key ของ date_str โดยให้ชื่อ "logDate"
                log_entries.append(log_data) #เป็นการนำข้อมูลไปใส่ในตัวแปร log_entries
             
        except Exception as error: #ถ้าได้รับ Error มา เราจะนำมาใส่ตัวแปร error
            print(f"Error processing line: {line}\n{error}") #เป็นการแสดง Error ของบรรทัดนั้น


#raw_json = json.load(log_entries)  #เริ่ม load Json มาไว้ในตัวแปร raw_json

# แปลงให้เป็น DataFrame ด้วย Pandas
df = pd.json_normalize(log_entries, sep='.')

# เลือกเฉพาะคอลัมน์ที่ต้องการจากฟิลด์ใน
df_clean = df[['fn', 'body.tmnId', 'body.transactionType', 'body.data.mobileNumber', 'body.data.moneyAmount', 'body.data.transactionDate']]

# เปลี่ยนชื่อคอลัมน์เพื่อแสดงใน Report ต้องเรียงลำดับฟิลด์ให้ถูกนะ
df_clean.columns = ['fn', 'tmn_id', 'transaction_type', 'mobile_number', 'money_amount', 'transaction_date']

# บันทึกเป็น CSV
df_clean.to_csv(output_file, index=False, encoding='utf-8-sig')

print(f"แปลงเสร็จแล้ว: {output_file}")
