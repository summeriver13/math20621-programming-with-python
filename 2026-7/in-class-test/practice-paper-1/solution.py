"""
MATH20621 in-class test 2026-7: model solutions to practice paper 1
(practice_paper_1.tex).

Comments are included here to explain the solutions. In the in-class test,
comments are not required, and are not marked.
"""

import math


# Question 1 (5 marks)
def cone_volume(r, h):
    return math.pi * r**2 * h / 3


# Question 2 (8 marks)
def is_palindrome(text):
    letters = ''
    for c in text:
        if c.isalpha():
            letters += c.lower()
    return letters == letters[::-1]


# Question 3 (12 marks)
def anagram_groups(words):
    # two words are anagrams exactly when their sorted letters are the same,
    # so use the sorted letters as a dictionary key
    groups = {}
    for word in words:
        key = ''.join(sorted(list(word)))
        if key in groups:
            groups[key].append(word)
        else:
            groups[key] = [word]

    # dictionaries keep keys in the order they were first added
    result = []
    for key in groups:
        if len(groups[key]) >= 2:
            result.append(groups[key])
    return result


# Question 4 (15 marks)
def number_to_words(n):
    if n < 0 or n > 999:
        raise ValueError("n must be between 0 and 999")

    small = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven',
             'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen',
             'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen',
             'nineteen']
    tens = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy',
            'eighty', 'ninety']

    hundreds = n // 100
    rest = n % 100

    # words for the last two digits
    if rest < 20:
        rest_words = small[rest]
    elif rest % 10 == 0:
        rest_words = tens[rest // 10]
    else:
        rest_words = tens[rest // 10] + '-' + small[rest % 10]

    if hundreds == 0:
        return rest_words
    if rest == 0:
        return small[hundreds] + ' hundred'
    return small[hundreds] + ' hundred and ' + rest_words


def main():
    # These tests check that the solutions above give the expected results.
    # Tests like these are not required or expected in the in-class test:
    # there will not be time to write them, and they are not marked.
    print(cone_volume(1.0, 3.0), 'should be about 3.14159')
    print(cone_volume(2.0, 1.5), 'should be about 6.28319')

    print(is_palindrome('racecar'), 'should be True')
    print(is_palindrome('A man, a plan, a canal: Panama!'), 'should be True')
    print(is_palindrome('Python'), 'should be False')
    print(is_palindrome('ab'), 'should be False')
    print(is_palindrome(''), 'should be True')
    print(is_palindrome('12 3!'), 'should be True')

    print(anagram_groups(['listen', 'cat', 'silent', 'dog', 'act', 'enlist',
                          'god', 'bird']),
          "should be [['listen', 'silent', 'enlist'], ['cat', 'act'], "
          "['dog', 'god']]")
    print(anagram_groups(['one', 'two']), 'should be []')
    print(anagram_groups([]), 'should be []')
    print(anagram_groups(['ab', 'b', 'ba', 'a']), "should be [['ab', 'ba']]")

    for n, expected in [(0, 'zero'), (7, 'seven'), (13, 'thirteen'),
                        (40, 'forty'), (42, 'forty-two'),
                        (100, 'one hundred'), (105, 'one hundred and five'),
                        (219, 'two hundred and nineteen'),
                        (370, 'three hundred and seventy'),
                        (999, 'nine hundred and ninety-nine')]:
        print(number_to_words(n), '| should be', expected)
    for bad in [-1, 1000]:
        try:
            number_to_words(bad)
            print('ERROR: no exception for', bad)
        except ValueError:
            print('ValueError raised for', bad, 'as it should be')


main()
