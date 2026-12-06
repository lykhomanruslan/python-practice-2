def longest_word(path):
    file=open(path, "r")
    lines=file.read().replace("\n", " ").split(" ")
    word=[lines[0]]
    for i in lines:
        if len(i)>len(word[-1]):
            word.append(i)
    result=word[-1]
    return result
