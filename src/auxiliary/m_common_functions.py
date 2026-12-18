

import typing
import itertools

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
    function_start_new_list:typing.Callable[[typing.Any], bool],
    bool_include_split_item:bool = True):

    list_partition = []

    for item in list_input:
        bool_new_list = function_start_new_list(item)

        if bool_new_list:
            yield list_partition
            list_partition = []

        if not bool_new_list or bool_include_split_item:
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

        def get_iterator_process_texts(
            text):

            list_section = []
            bool_in_text = False
            c_last = ""

            for c in text:
                if c == "\"" and c_last != "\\":
                    bool_in_text = not bool_in_text
                    if not bool_in_text:
                        yield ("\"" + "".join(list_section) + "\"", )
                        list_section = []
                else:
                    if bool_in_text:
                        list_section \
                            .append(c)
                    else:
                        yield c
                c_last = c

            if bool_in_text:
                raise m_shared.LanguageViolation(
                        index_line=index_line,
                        text="String not terminated.")

        def get_list_process_comments(
            iterable_tokens:typing.Iterable):

            list_return = []
            token_last = ""

            for token in iterable_tokens:
                if token == "#":
                    if token_last == " ":
                        del list_return[-1]
                        break
                    else:
                        raise m_shared.LanguageViolation(
                            index_line=index_line,
                            text="No whitespace before comment.")
                list_return \
                    .append(token)

                token_last = token

            return list_return

        def get_iterator_process_brackets(
            iterable_tokens:typing.Iterable[typing.Union[str, typing.Tuple[str]]]):

            list_tokens_in_bracket = []
            int_level_grouping = 0

            for item_token in iterable_tokens:
                bool_bracket_start = False
                bool_bracket_end = False

                if item_token == "[":
                    if int_level_grouping == 0:
                        bool_bracket_start = True

                    int_level_grouping = int_level_grouping + 1
                elif item_token == "]":
                    if int_level_grouping == 0:
                        raise m_shared.LanguageViolation(
                                index_line=index_line,
                                text="Too many closing brackets")
                    if int_level_grouping == 1:
                        bool_bracket_end = True

                    int_level_grouping = int_level_grouping - 1

                if bool_bracket_end:
                    yield (list(get_iterator_tokens(list_tokens_in_bracket)), )
                    list_tokens_in_bracket = []
                elif int_level_grouping > 0:
                    if not bool_bracket_start:
                        list_tokens_in_bracket \
                            .append(item_token)
                else:
                    yield item_token

            if int_level_grouping > 0:
                raise m_shared.LanguageViolation(
                        index_line=index_line,
                        text="Unclosed brackets.")

        def get_iterator_tokens(
            iterable_tokens:typing.Iterable[typing.Union[str, typing.Tuple[str]]]):

            list_tokens_section = []
            item_token_last = ""

            for item_token in itertools.chain(get_iterator_process_brackets(iterable_tokens), [" "]):
                if isinstance(item_token, tuple):
                    yield item_token \
                        [0]
                elif item_token != " ":
                    list_tokens_section \
                        .append(item_token)
                else:
                    if item_token_last == " ":
                        raise m_shared.LanguageViolation(
                                index_line=index_line,
                                text="Two consecutive whitespaces are not allowed.")
                    if len(list_tokens_section) > 0:
                        yield "" \
                            .join(list_tokens_section)
                    list_tokens_section = []

                item_token_last = item_token

        return list(
                get_iterator_tokens(
                    get_list_process_comments(
                        get_iterator_process_texts(text_line))))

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

