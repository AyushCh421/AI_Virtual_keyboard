word_bank = [
    "hello",
    "help",
    "helmet",
    "python",
    "project",
    "computer",
    "science",
    "student",
    "study",
    "keyboard",
    "virtual",
    "google",
    "opencv",
    "mediapipe",
    "internship"
]


def get_suggestions(prefix):

    if not prefix:
        return []

    prefix = prefix.lower()

    matches = []

    for word in word_bank:

        if word.startswith(prefix):
            matches.append(word)

    return matches[:3]