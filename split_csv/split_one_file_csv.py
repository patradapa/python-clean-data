import pandas as pd

def split_csv_by_rows(file_path, rows_per_file):
    df = pd.read_csv(file_path)
    total_rows = len(df)
    num_files = (total_rows // rows_per_file) + (1 if total_rows % rows_per_file else 0)
    
    for i in range(num_files):
        start = i * rows_per_file
        end = start + rows_per_file
        df_chunk = df.iloc[start:end]
        output_file = f"{file_path[:-4]}_part{i+1}.csv"
        df_chunk.to_csv(output_file, index=False)
        print(f"Saved {output_file}")

# เรียกใช้ฟังก์ชัน
split_csv_by_rows("data_master.csv", 100000)