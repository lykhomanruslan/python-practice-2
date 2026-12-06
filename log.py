def log(severity, text):
    file=open("info.log", "a")
    file.write(f"{severity}: {text}\n")
    file.close()
