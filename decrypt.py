import os
from itertools import cycle

def derive_key(password: str) -> bytes:
    """Convert password to bytes key"""
    return password.encode('utf-8')

def xor_data(data: bytes, key: bytes) -> bytes:
    """XOR bytes with key using cycle for any size"""
    return bytes([b ^ k for b, k in zip(data, cycle(key))])

def read_all(f, n: int) -> bytes:
    """Read exactly n bytes from file, raise EOFError if not enough"""
    buf = b''
    while len(buf) < n:
        chunk = f.read(n - len(buf))
        if not chunk:
            raise EOFError("Unexpected end of file while reading")
        buf += chunk
    return buf

def unpack_folder(input_file: str, output_folder: str, password: str):
    key = derive_key(password)
    with open(input_file, 'rb') as f:
        while True:
            len_bytes = f.read(4)
            if not len_bytes:
                break
            name_len = int.from_bytes(len_bytes, 'big')
            rel_path = read_all(f, name_len).decode('utf-8')
            data_len = int.from_bytes(read_all(f, 8), 'big')
            raw_data = read_all(f, data_len)
            data = xor_data(raw_data, key)

            out_path = os.path.join(output_folder, rel_path)
            os.makedirs(os.path.dirname(out_path), exist_ok=True)

            # Write file
            with open(out_path, 'wb') as out_file:
                out_file.write(data)
            print(f"Wrote: {out_path} ({os.path.getsize(out_path)} bytes)")

def main():
    input_file = "encrypted"
    if not os.path.exists(input_file):
        print(f"Encrypted file '{input_file}' not found in current directory.")
        return

    password = input("Enter password: ")
    folder_name = input("Folder name to extract to in current directory: ").strip()
    if not folder_name:
        print("Invalid folder name.")
        return

    output_folder = os.path.join(os.getcwd(), folder_name)
    os.makedirs(output_folder, exist_ok=True)

    unpack_folder(input_file, output_folder, password)
    print(f"Folder decrypted into '{output_folder}'")

if __name__ == "__main__":
    main()
