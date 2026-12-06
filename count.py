def count(path):
    file=open(path, "r")
    lines=file.read().replace("\n", " ").split(" ")
    words=len(lines)
    symbols=0
    for i in lines:
        x=len(i)
        symbols+=x
    file.close()
    result=[symbols+words-1, words-1]
    return result
