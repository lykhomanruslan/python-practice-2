def ator(num):
    if num <= 0 or num > 3999:
        return None

    roman = ""

    while num > 0:
        match num:
            case n if n >= 1000:
                roman = roman + "M"
                num = num - 1000
            case n if n >= 900:
                roman = roman + "CM"
                num = num - 900
            case n if n >= 500:
                roman = roman + "D"
                num = num - 500
            case n if n >= 400:
                roman = roman + "CD"
                num = num - 400
            case n if n >= 100:
                roman = roman + "C"
                num = num - 100
            case n if n >= 90:
                roman = roman + "XC"
                num = num - 90
            case n if n >= 50:
                roman = roman + "L"
                num = num - 50
            case n if n >= 40:
                roman = roman + "XL"
                num = num - 40
            case n if n >= 10:
                roman = roman + "X"
                num = num - 10
            case n if n >= 9:
                roman = roman + "IX"
                num = num - 9
            case n if n >= 5:
                roman = roman + "V"
                num = num - 5
            case n if n >= 4:
                roman = roman + "IV"
                num = num - 4
            case _:
                roman = roman + "I"
                num = num - 1

    return roman
