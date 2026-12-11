import base64

def encode(text):
    return base64.b64encode(text.encode()).decode()

def decode(text):
    return base64.b64decode(text.encode()).decode()

def main():
    text = input("Entrer le text a encodée : ")
    encoded = encode(text)
    print(f"text encodée : {encoded}")
    decoded = decode(encoded)
    print(f"text decodée: {decoded}")

if __name__ == "__main__":
    main()
