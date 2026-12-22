

import os

from src.auxiliary import m_shared
from src.translator import m_translator_minim_to_python




def main():

    PATH_DOCUMENTATION = "documentation/"
    PATH_DIRECTORY_IN = PATH_DOCUMENTATION + "in/"
    PATH_DIRECTORY_OUT = PATH_DOCUMENTATION + "out/"

    def translate_file(
        name_file):

        path_in = PATH_DIRECTORY_IN \
            + name_file \
            + ".minim"

        with open(path_in, "r", encoding="utf-8") as file_minim:
            text_minim = file_minim \
                .read()

        text_python_main = m_translator_minim_to_python.get_text_python(text_minim)

        with open(PATH_DIRECTORY_OUT + name_file + ".py", "w", encoding="utf-8") as file_python:
            file_python \
                .write(text_python_main)

    try:
        for name_file in os.listdir(PATH_DIRECTORY_IN):
            translate_file(name_file.partition(".")[0])
    except m_shared.LanguageViolation as language_violation:
        print("Error in translation: file \"" + name_file + "\", " + str(language_violation))
        return None

    print("All translations successful.")

    from documentation.out import example

    example.np_Main(" ")

    return None


if __name__ == "__main__":
    main()

