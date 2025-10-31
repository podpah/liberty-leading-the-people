import os

FILE_NAME = "encrypted"
CHUNK_SIZE_MB = 99

def split_file(file_path, chunk_size_mb=99):
    chunk_size = chunk_size_mb * 1024 * 1024
    with open(file_path, 'rb') as f:
        chunk_num = 1
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            chunk_file = f"{file_path}.p" + str(chunk_num)
            with open(chunk_file, 'wb') as cf:
                cf.write(chunk)
            chunk_num += 1
    os.remove(file_path)
    print("Splitting complete, original file removed")

def combine_file(fname):
    parts = sorted([f for f in os.listdir('.') if f.startswith(fname + ".p")], key=lambda x: int(x.split(".p")[1]))
    if not parts:
        print("No parts found")
        return
    with open(fname, 'wb') as out:
        for part in parts:
            with open(part, 'rb') as pf:
                out.write(pf.read())
            os.remove(part)
    print("Combining complete, parts removed")

if __name__ == "__main__":
    if os.path.exists(FILE_NAME):
        split_file(FILE_NAME, CHUNK_SIZE_MB)
    elif any(f.startswith(FILE_NAME + ".p") for f in os.listdir('.')):
        combine_file(FILE_NAME)
    else:
        print("No file or chunks found")
