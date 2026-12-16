"""
MATH20621 in-class test 2026-7: model solutions to practice paper 3
(practice_paper_3.tex).

Comments are included here to explain the solutions. In the in-class test,
comments are not required, and are not marked.
"""

import copy


# Question 1 (5 marks)
def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


# Question 2 (8 marks)
def clip(grid, low, high):
    # a deep copy, so that changing the copy cannot change grid; a shallow
    # copy grid[:] would share the rows with grid
    result = copy.deepcopy(grid)
    for row in result:
        for c in range(len(row)):
            if row[c] < low:
                row[c] = low
            elif row[c] > high:
                row[c] = high
    return result


# Question 3 (12 marks)
def top_students(marks):
    best = 0
    names = []
    for name, student_marks in marks.items():
        if len(student_marks) == 0:
            continue
        average = sum(student_marks) / len(student_marks)
        if len(names) == 0 or average > best:
            best = average
            names = [name]
        elif average == best:
            names.append(name)
    return sorted(names)


# Question 4 (15 marks)
def elimination_order(n, k):
    people = list(range(1, n + 1))
    order = []
    i = 0
    while len(people) > 0:
        # count k people on from position i (which counts as the first);
        # the % wraps the count around the circle
        i = (i + k - 1) % len(people)
        order.append(people[i])
        # remove that person; the next count starts from whoever is now at
        # position i
        people = people[:i] + people[i + 1:]
    return order


def main():
    # These tests check that the solutions above give the expected results.
    # Tests like these are not required or expected in the in-class test:
    # there will not be time to write them, and they are not marked.
    for year, expected in [(2024, True), (2026, False), (1900, False),
                           (2000, True), (2100, False), (1600, True)]:
        print(is_leap_year(year), 'should be', expected)

    grid = [[1, 9, 4], [-3, 5, 12]]
    print(clip(grid, 0, 10), 'should be [[1, 9, 4], [0, 5, 10]]')
    print(grid, 'should be unchanged: [[1, 9, 4], [-3, 5, 12]]')
    print(clip([[5]], 5, 5), 'should be [[5]]')
    print(clip([[2.5, 7.0]], 3, 6), 'should be [[3, 6]]')

    marks = {'zoe': [70, 80], 'adam': [75], 'bea': [60, 90], 'cal': [74, 76],
             'dev': []}
    print(top_students(marks), "should be ['adam', 'bea', 'cal', 'zoe']")
    print(top_students({'zoe': [70, 80], 'adam': [75], 'bea': [60, 90],
                        'dev': [], 'eli': [50, 60, 70]}),
          "should be ['adam', 'bea', 'zoe']")
    print(top_students({'ann': [50, 60], 'bob': [56], 'cy': [40]}),
          "should be ['bob']")
    print(top_students({}), 'should be []')
    print(top_students({'x': []}), 'should be []')

    print(elimination_order(7, 3), 'should be [3, 6, 2, 7, 5, 1, 4]')
    print(elimination_order(5, 1), 'should be [1, 2, 3, 4, 5]')
    print(elimination_order(4, 2), 'should be [2, 4, 3, 1]')
    print(elimination_order(1, 5), 'should be [1]')
    print(elimination_order(3, 10), 'should be [1, 3, 2]')
    print(elimination_order(0, 3), 'should be []')


main()
