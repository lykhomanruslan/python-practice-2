def analyze_courses(course_a,course_b):
    dic={
        'all': course_b.union(course_a),
        'both': course_b.intersection(course_a),
        'disjoint': course_b.isdisjoint(course_a),
        'only_a': course_a.difference(course_b),
        'only_b': course_b.difference(course_a)
        }
    return dic


course_math = { "Alice", "Bob", "Charlie", "Diana" }
course_cs   = { "Charlie", "Diana", "Eve", "Frank" }
print(analyze_courses( course_math, course_cs ))
