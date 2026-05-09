SBOX = [(i * 7 + 3) % 256 for i in range(256)]
def sbox(x):
    return SBOX[x % 8]


def F(x, k):
    k=k%256
    x = x ^ k
    x = sbox(x)
    x = (x * 3) % 256
    return x




def FL(x, k):
    return x ^ (k & 0xFF)


def FL_inv(x, k):
    return x ^ (k & 0xFF)



def encrypt(text: str, key: int) -> str:
    data = text.encode()

    if len(data) % 2 != 0:
        data += b'\x00'

    result = bytearray()

    for i in range(0, len(data), 2):
        L = data[i]
        R = data[i + 1]

        for r in range(4):
            temp = L ^ F(R, key)
            L = R
            R = temp

            if r == 2:
                L = FL(L, key)
                R = FL_inv(R, key)

        result.extend([L, R])

    return result.hex()



def decrypt(cipher_hex: str, key: int) -> str:
    data = bytes.fromhex(cipher_hex)
    result = bytearray()

    for i in range(0, len(data), 2):
        L = data[i]
        R = data[i + 1]

        for r in reversed(range(4)):

            if r == 2:
                L = FL_inv(L, key)
                R = FL(R, key)

            temp = R ^ F(L, key)
            R = L
            L = temp

        result.extend([L, R])

    return result.rstrip(b'\x00').decode()



text = "Hello Camellia"
key = 45

cipher = encrypt(text, key)
plain = decrypt(cipher, key)

print("Original :", text)
print("Encrypted:", cipher)
print("Decrypted:", plain)
