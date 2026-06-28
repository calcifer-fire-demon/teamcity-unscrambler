import argparse
import binascii

from Crypto.Cipher import DES3

def decrypt_teamcity_zxx(scrambled_text):
    # The static 3DES key used by TeamCity for 'zxx' secrets
    KEY = binascii.unhexlify("3d160b396e59ecff00636f883704f70a0b2d47a7159d3633")
    
    if not scrambled_text.startswith("zxx"):
        return "Error: Not a 'zxx' scrambled string."

    try:
        # Strip the 'zxx' prefix and convert hex to bytes
        ciphertext = binascii.unhexlify(scrambled_text[3:])
        
        # Initialize 3DES in ECB mode
        cipher = DES3.new(KEY, DES3.MODE_ECB)
        
        # Decrypt and decode as UTF-16 Little Endian
        decrypted_raw = cipher.decrypt(ciphertext)
        return decrypted_raw.decode('utf-8').rstrip('\x00')
    except Exception as e:
        return f"Decryption failed: {str(e)}"

def main():
    parser = argparse.ArgumentParser(
        description="Decrypt TeamCity 'zxx' scrambled secrets."
    )
    parser.add_argument(
        "scrambled",
        help="Scrambled string starting with 'zxx'",
    )
    args = parser.parse_args()
    print(decrypt_teamcity_zxx(args.scrambled))


if __name__ == "__main__":
    main()
