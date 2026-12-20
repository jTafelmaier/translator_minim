

import typing




def np_Unchanged(
    item_input:typing.Any):

    return item_input


def np_StartFrom(
    item_input:typing.Any,
    item_other:typing.Any):

    return item_other


def np_Unite(
    item_input:typing.Any,
    function_1:typing.Callable[[typing.Any], typing.Any],
    function_2:typing.Callable[[typing.Any], typing.Any]):

    return function_2(
        function_1(item_input))


def np_If(
    item_input:typing.Any,
    function_condition:typing.Callable[[typing.Any], bool],
    function_then:typing.Callable[[typing.Any], typing.Any],
    function_else:typing.Callable[[typing.Any], typing.Any]):

    if function_condition(item_input):
        return function_then(item_input)
    else:
        return function_else(item_input)


def np_And(
    bool_input:bool,
    bool_arg:bool):

    return bool_input \
        and bool_arg


def np_Or(
    bool_input:bool,
    bool_arg:bool):

    return bool_input \
        or bool_arg


def np_Equals(
    int_input:int,
    int_arg:int):

    return int_input \
        == int_arg


def np_SmallerThan(
    int_input:int,
    int_threshold:int):

    return int_input \
        < int_threshold


def np_GreaterThan(
    int_input:int,
    int_threshold:int):

    return int_input \
        > int_threshold


def np_ToText(
    int_input:int):

    return str(int_input)


def np_ToInteger(
    text_input:str):

    return int(text_input)


def np_Plus(
    int_input:int,
    int_to_add:int):

    return int_input \
        + int_to_add


def np_Minus(
    int_input:int,
    int_arg:int):

    return int_input \
        - int_arg


def np_DivideDecimal(
    int_input:int,
    int_arg:int):

    return float(int_input) \
        / int_arg


def np_IsAlphabetic(
    text_input:str):

    return text_input \
        .isalpha()


def np_AddLeft(
    text_input:str,
    text_to_add:str):

    return text_to_add \
        + text_input


def np_AddRight(
    text_input:str,
    text_to_append:str):

    return text_input \
        + text_to_append


def np_Wrap(
    text_input:str,
    text_left:str,
    text_right:str):

    return text_left \
        + text_input \
        + text_right


def np_Replace(
    text_input:str,
    text_old:str,
    text_new:str):

    return text_input \
        .replace(
            text_old,
            text_new)


def np_Reversed(
    text_input:str):

    return text_input \
        [::-1]


def np_Lowercase(
    text_input:str):

    return text_input \
        .lower()


def np_Uppercase(
    text_input:str):

    return text_input \
        .upper()


def np_Titlecase(
    text_input:str):

    return text_input \
        .title()


def np_Split(
    text_input:str,
    text_separator:str):

    return text_input \
        .split(text_separator)


def np_LeftOf(
    text_input:str,
    text_separator:str):

    return text_input \
        .partition(text_separator) \
        [0]


def np_RightOf(
    text_input:str,
    text_separator:str):

    return text_input \
        .rpartition(text_separator) \
        [-1]


def np_WriteToConsoleAs(
    item_input:typing.Any,
    function:typing.Callable[[typing.Any], str]):

    print(function(item_input))

    return item_input


def np_WriteToConsole(
    text_input:str):

    np_WriteToConsoleAs(
        item_input=text_input,
        function=np_Unchanged)

    return text_input


def np_Map(
    list_items:typing.List,
    function:typing.Callable[[typing.Any], typing.Any]):

    return list(
            map(
                function,
                list_items))


def np_Filter(
    list_items:typing.List,
    function:typing.Callable[[typing.Any], bool]):

    return list(
            filter(
                function,
                list_items))


def np_Join(
    list_texts_input:typing.List[str],
    text_join:str):

    return text_join \
        .join(list_texts_input)


def np_Sum(
    list_integers_input:typing.List[int]):

    return sum(list_integers_input)


def np_Length(
    list_input:typing.List):

    return len(list_input)


def np_AtIndex(
    list_input:typing.List,
    index:int):

    return list_input \
        [index]

