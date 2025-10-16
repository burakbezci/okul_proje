def check_license():
    try:
        with open("lisans.key", "r") as f:
            key = f.read().strip()
            if key == "OKUL-12345":
                return True
            else:
                return False
    except FileNotFoundError:
        return False
