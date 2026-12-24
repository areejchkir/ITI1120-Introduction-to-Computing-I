import string

def open_file():
    '''None->file object
    See the assignment text for what this function should do'''
    
    # YOUR CODE GOES HERE
    fp = None
    while fp is None:
        file_name = input("Enter the name of the file: ").strip()
        try:
            fp = open(file_name, "r", encoding="UTF-8")
        except FileNotFoundError:
            print("There is no file with that name. Try again.")
    return fp


# Helper Function 1 
def remove_punctuation(word):
    '''(str)->str
    Returns the word without punctuation.
    '''
    result = ""
    for char in word:
        if char not in string.punctuation + "’‘":
            result += char
    return result


# Helper Function 2 
def is_word(word):
    '''(str)->bool
    Returns True if the word contains only alphabetic
    characters and has at least two characters.
    '''
    return word.isalpha() and len(word) >= 2


# Helper Function 3
def process_line(line):
    '''(str)->list of str
    Returns a list of valid lowercase words
    without punctuation from the given line.
    '''    
    words = line.lower().split()
    result = []
    for word in words:
        word = remove_punctuation(word)
        if is_word(word):
            result.append(word)
    return result


def read_file(fp):
    '''(file object)->dict
    See the assignment text for what this function should do'''
    # YOUR CODE GOES HERE
    D = {}
    line_number = 0
    for line in fp:
        line_number += 1
        words = process_line(line)
        for word in words:
            if word in D:
                D[word].add(line_number)
            else:
                D[word] = {line_number}
    return D


def find_coexistance(D, query):
    '''(dict,str)->list
    See the assignment text for what this function should do'''
    # YOUR CODE GOES HERE
    words = query.lower().split()
    result = set()
    for i in range(len(words)):
        word = remove_punctuation(words[i])
        if word in D:
            if i == 0:
                result = D[word]
            else:
                result = result.intersection(D[word])
        else:
            return []
    return sorted(result)
    

##############################
# main
##############################
file=open_file()
d=read_file(file)
query=input("Enter one or more words separated by spaces, or 'q' to quit: ").strip().lower()


# YOUR CODE GOES HERE

while query != "q":
    words = query.split()
    valid = True
    i = 0

    if len(words) == 0:
        print("Word '' not in the file.")
        valid = False

    while i < len(words) and valid:
        word = remove_punctuation(words[i])

        if word not in d:
            print("Word '" + word + "' not in the file.")
            valid = False

        i += 1

    if valid:
        result = find_coexistance(d, query)

        if len(result) == 0:
            print("The one or more words you entered does not coexist in a same line of the file.")
        else:
            print("The one or more words you entered coexisted in the following lines of the file:")
            print(*result)

    query = input("Enter one or more words separated by spaces, or 'q' to quit: ").strip().lower()