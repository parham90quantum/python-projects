================================================================================
FILE ENCRYPTION & DECRYPTION TOOL
================================================================================

A simple file encryption/decryption tool using Base64 encoding.
Supports Persian text in the interface.

================================================================================
TECHNOLOGIES
================================================================================

- Python 3.x
- Base64 (encoding/decoding)
- arabic_reshaper (Persian text support)
- bidi (Persian text support)

================================================================================
FILES
================================================================================

encoder.py - Encrypts a file to Base64 format
decoder.py - Decrypts a Base64 file back to original

================================================================================
HOW TO USE (encoder.py)
================================================================================

1. Run encoder.py
2. Enter the path to the input file
3. Enter the output directory
4. The encrypted file will be saved as: Encrypted_file.qparham90

python encoder.py

================================================================================
HOW TO USE (decoder.py)
================================================================================

1. Run decoder.py
2. Enter the path to the encrypted file
3. Enter the output directory
4. Enter the output filename with extension

python decoder.py

================================================================================
SAMPLE USAGE
================================================================================

INPUT:   document.txt
OUTPUT:  Encrypted_file.qparham90 (encrypted)

INPUT:   Encrypted_file.qparham90
OUTPUT:  document_recovered.txt (decrypted)

================================================================================
AUTHOR
================================================================================

Parham Quantum

================================================================================