def triangle_area(b,h):
    if b<=0 or h<=0:
        raise ValueError
    try:
        count=b*h/2
        x=float(b)
        y=float(h)
        area=float(count)
        return area
    except ValueError:
        return None
print(triangle_area(5,7))
