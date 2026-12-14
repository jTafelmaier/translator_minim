

import typing

from src.auxiliary import m_shared




KEY_INDEX_LINE = "index_line"
KEY_LIST_TOKENS = "list_tokens"


def get_tuple_lists_partition(
    list_items:typing.List,
    function_separate:typing.Callable[[typing.Any], bool]):

    list_partition = []

    list_separator = []

    iterator_texts = iter(list_items)

    for item in iterator_texts:
        if function_separate(item):
            list_separator \
                .append(item)
            break
        list_partition \
            .append(item)

    return (
        list_partition,
        list_separator,
        list(iterator_texts))


def get_iterator_lists_split(
    list_input:typing.List,
    function_start_new_list:typing.Callable[[typing.Any], bool]):

    list_partition = []

    for item in list_input:

        if function_start_new_list(item):
            yield list_partition
            list_partition = []

        list_partition \
            .append(item)

    yield list_partition


def get_text_indented_one_level(
    text:str):

    def get_text_line_indented(
        text_line:str):

        if text_line == "":
            return text_line

        return "    " \
            + text_line

    return "\n" \
        .join(
            map(
                get_text_line_indented,
                text \
                    .split("\n")))


def get_item_tokens(
    text:str):

    def get_list_tokens_line(
        pair_line:typing.Tuple[int, str]):

        index_line, \
        text_line = pair_line

        def get_iterator_tokens(
            text:str):

            int_level_grouping = 0

            bool_in_string = False

            character_last = "\n"

            list_characters_current = []

            # TODO refactor
            for character in text:

                bool_whitespace_token = False

                bool_termination_token = False

                bool_bracket_start = False

                bool_bracket_end = False

                if not bool_in_string:
                    if character == "#":
                        break
                    elif character == "[":
                        if int_level_grouping == 0:
                            bool_bracket_start = True

                        int_level_grouping = int_level_grouping + 1
                    elif character == "]":
                        if int_level_grouping == 0:
                            raise m_shared.LanguageViolation(
                                    index_line=index_line,
                                    text="Too many closing brackets")
                        if int_level_grouping == 1:
                            bool_bracket_end = True

                        int_level_grouping = int_level_grouping - 1
                    elif character == " ":
                        if character_last == " ":
                            raise m_shared.LanguageViolation(
                                    index_line=index_line,
                                    text="Two consecutive whitespaces are not allowed.")
                        bool_whitespace_token = True

                if character == "\"" and character_last != "\\":
                    bool_in_string = not bool_in_string
                    if not bool_in_string:
                        bool_termination_token = True

                if bool_bracket_start:
                    list_characters_current \
                        .append(" ")

                elif bool_bracket_end:
                    yield list(get_iterator_tokens(
                            "" \
                                .join(list_characters_current)))

                    list_characters_current = []

                elif int_level_grouping == 0 and (bool_termination_token or bool_whitespace_token):

                    # TODO refactor
                    if bool_termination_token:
                        list_characters_current \
                            .append(character)

                    text_current = "" \
                        .join(list_characters_current)

                    list_characters_current = []

                    if text_current != "":
                        yield text_current

                else:
                    list_characters_current \
                        .append(character)

                character_last = character

            if bool_in_string:
                raise m_shared.LanguageViolation(
                        index_line=index_line,
                        text="String not terminated.")

            if len(list_characters_current) > 0:
                yield "" \
                    .join(list_characters_current)

            if int_level_grouping > 0:
                raise m_shared.LanguageViolation(
                        index_line=index_line,
                        text="Unclosed brackets.")

        return list(get_iterator_tokens(text_line))

    def get_list_or_dict_tokens_section(
        list_pairs_lines:typing.List[typing.Tuple[int, str]]):

        def get_list_or_dict_tokens_section_remove_indentation(
            list_partition:typing.List):

            return get_list_or_dict_tokens_section(
                    [list_partition[0]] \
                        + list(
                            map(
                                lambda pair_line: (
                                    pair_line[0],
                                    pair_line[1][4:]),
                                list_partition[1:])))

        # TODO when list_pairs_lines is empty?

        if len(list_pairs_lines) == 1:

            pair_line = list_pairs_lines \
                [0]

            index_line = pair_line \
                [0]

            return {
                KEY_INDEX_LINE: index_line,
                KEY_LIST_TOKENS: get_list_tokens_line(pair_line)}

        return list(
                map(
                    get_list_or_dict_tokens_section_remove_indentation,
                    list(
                        get_iterator_lists_split(
                            list_pairs_lines,
                            lambda pair_line: not pair_line[-1].startswith("    ")))
                        [1:]))

    return get_list_or_dict_tokens_section(
            list(
                filter(
                    lambda pair_line: pair_line[-1] != "",
                    enumerate(
                        text \
                            .split("\n")))))

