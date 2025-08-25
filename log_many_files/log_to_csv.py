# สำหรับการทำงานที่มีหลายไฟล์
# ชุด Code นี้สำหรับการ Clean log ที่เป็น text จาก aws ให้เป็น File Json และมีการ write File Json ออกมาด้วย

import json
import pandas as pd
import os


# Get the list of all files and directories
path = "./log/"
print("Files and directories in '", path, "' :")

log_files = []

# Iterate directory
for file_path in os.listdir(path):  #มีไฟล์อะไรใน folder บ้าง
    # check if current file_path is a file
    full_path = os.path.join(path, file_path) #เอา path กับชื่อ file มา join กัน
    if os.path.isfile(full_path):
        # add filename to list
        log_files.append(full_path)
print(log_files)


#
for e in log_files:
    input_file = e    # เปลี่ยนชื่อไฟล์ของเรา โดย i จะกลายเป็นเลข File เรา
    file_name = os.path.basename(input_file)
    print(file_name)
    only_name, _ = os.path.splitext(file_name)
    print(only_name)
    output_file = f'log_json/{only_name}.json'  # ไฟล์ JSON ที่จะ write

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

    # # บันทึกผลลัพธ์เป็นไฟล์ JSON
    # with open(output_file, 'w', encoding='utf-8') as out_put: #สร้างไฟล์ Json 
    #     json.dump(log_entries, out_put, indent=2, ensure_ascii=False) #เอาข้อมูลทั้งหมดเขียนใน File Json

    # print(f"แปลงสำเร็จ: บันทึกข้อมูลที่ '{output_file}'") #แสดงข้อความเมื่อทำงานเสร็จสิ้น



        # แปลงให้เป็น DataFrame ด้วย Pandas
        df = pd.json_normalize(log_entries, sep='.')

        # เลือกเฉพาะคอลัมน์ที่ต้องการจากฟิลด์ใน
        df_clean = df[['fn', 'body.tmnId', 'body.transactionType', 'body.data.mobileNumber', 'body.data.moneyAmount', 'body.data.transactionDate']]

        # เปลี่ยนชื่อคอลัมน์เพื่อแสดงใน Report ต้องเรียงลำดับฟิลด์ให้ถูกนะ
        df_clean.columns = ['fn', 'tmn_id', 'transaction_type', 'mobile_number', 'money_amount', 'transaction_date']

        # บันทึกเป็น CSV
        df_clean.to_csv(f'{only_name}.csv', index=False, encoding='utf-8-sig')

        print(f"แปลงเสร็จแล้ว: {only_name}.csv")
