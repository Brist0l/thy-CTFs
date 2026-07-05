flag = b"flag_CTF{dWpoZGFfY2hhbWFuCg==}"
key = 0x42

encoded = [b ^ key for b in flag]

print(", ".join(f"0x{x:02x}" for x in encoded))
