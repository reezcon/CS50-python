import re

def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    octet = r"([0-9]\d?|1\d\d|2[0-4]\d|25[0-5])"
    return bool(re.fullmatch(rf"^{octet}\.{octet}\.{octet}\.{octet}$", ip))

if __name__ == "__main__":
    main()
