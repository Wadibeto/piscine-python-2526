def do_punishment(first_part, second_part, nb_lines):
    if nb_lines is None or nb_lines <= 0:
        return ""
    a = str(first_part).strip()
    b = str(second_part).strip()
    sentence = f"{a} {b}"
    sentence = sentence.rstrip()
    sentence = sentence.rstrip(" .") + "."
    return " ".join([sentence] * nb_lines)
