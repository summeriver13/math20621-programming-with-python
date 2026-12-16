"""
MATH20621 in-class test 2026-7: model solutions to practice paper 2
(practice_paper_2.tex).

Comments are included here to explain the solutions. In the in-class test,
comments are not required, and are not marked.
"""


# Question 1 (5 marks)
def geometric_sum(a, r, n=10):
    return a * (1 - r**n) / (1 - r)


# Question 2 (8 marks)
def mean_reading(filename):
    total = 0.0
    count = 0
    with open(filename, mode='r', encoding='utf8') as f:
        for line in f:
            try:
                value = float(line)
            except ValueError:
                # blank line or not a number: skip it
                continue
            total += value
            count += 1

    if count == 0:
        raise ValueError("no valid readings")
    return total / count


# Question 3 (12 marks)
def wrap_text(text, width):
    lines = []
    current = ''
    for word in text.split():
        if current == '':
            current = word
        elif len(current) + 1 + len(word) <= width:
            current += ' ' + word
        else:
            lines.append(current)
            current = word
    if current != '':
        lines.append(current)
    return lines


# Question 4 (15 marks)
def balanced(s):
    # open_brackets holds the brackets opened but not yet closed, with the
    # most recently opened one at the end
    match = {')': '(', ']': '[', '}': '{'}
    open_brackets = []
    for c in s:
        if c in '([{':
            open_brackets.append(c)
        elif c in ')]}':
            if len(open_brackets) == 0 or open_brackets[-1] != match[c]:
                return False
            open_brackets = open_brackets[:-1]
    return len(open_brackets) == 0


def main():
    # These tests check that the solutions above give the expected results.
    # Tests like these are not required or expected in the in-class test:
    # there will not be time to write them, and they are not marked.
    print(geometric_sum(1, 0.5), 'should be about 1.998046875')
    print(geometric_sum(3, 2, 4), 'should be 45.0')
    print(geometric_sum(5, -1, 3), 'should be 5.0')

    # make a test file for Question 2 in the current working directory
    with open('practice_readings.txt', mode='w', encoding='utf8') as f:
        f.write('12.5\nn/a\n7.5\n\n  4\nERROR 99\n')
    print(mean_reading('practice_readings.txt'), 'should be 8.0')
    with open('practice_readings_bad.txt', mode='w', encoding='utf8') as f:
        f.write('none\n\n')
    try:
        mean_reading('practice_readings_bad.txt')
        print('ERROR: no exception')
    except ValueError:
        print('ValueError raised, as it should be')

    text = 'The quick brown fox jumps over the lazy dog'
    print(wrap_text(text, 10),
          "should be ['The quick', 'brown fox', 'jumps over', 'the lazy', "
          "'dog']")
    print(wrap_text(text, 15),
          "should be ['The quick brown', 'fox jumps over', 'the lazy dog']")
    print(wrap_text('  a   bb  ccc ', 4), "should be ['a bb', 'ccc']")
    print(wrap_text('an extraordinarily long word', 6),
          "should be ['an', 'extraordinarily', 'long', 'word']")
    print(wrap_text('', 10), 'should be []')

    for s, expected in [('(a[b]{c})', True), ('', True), ('no brackets', True),
                        ('([)]', False), ('((', False), ('())', False),
                        (')(', False), ('{[()()]}[]', True), ('[}', False),
                        ('print(x[0]', False)]:
        print(balanced(s), 'should be', expected)


main()
