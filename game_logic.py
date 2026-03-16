import random
from wordfreq import top_n_list

# Load common English words
word_list = [w.lower() for w in top_n_list("en", 5000) if len(w) > 2 and w.isalpha()]

used_words = set()


def get_valid_words(start_letter):
    return [
        w for w in word_list
        if w.startswith(start_letter)
        and w not in used_words
    ]


def ai_choose_word(letter):

    valid_words = get_valid_words(letter)

    if not valid_words:
        return None

    word = random.choice(valid_words)

    used_words.add(word)

    return word


def validate_user_word(word, expected_letter):

    word = word.lower().strip()

    if not word.startswith(expected_letter):
        return False, "Word must start with " + expected_letter

    if word not in word_list:
        return False, "Word not in dictionary"

    if word in used_words:
        return False, "Word already used"

    used_words.add(word)

    return True, "Valid"