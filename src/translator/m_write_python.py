



import typing

from src.auxiliary import m_common_functions
from src.auxiliary import m_shared






def get_text_python_definition(
    dict_definition:typing.Dict):

    TEXT_PREFIX_TO_AVOID_NAME_CLASHES = "np_"
    TEXT_INPUT = TEXT_PREFIX_TO_AVOID_NAME_CLASHES \
        + "input"
    TEXT_FUNCTION = TEXT_PREFIX_TO_AVOID_NAME_CLASHES \
        + "function_"

    def get_text_type_python(
        item_type_minim:typing.Union[str, typing.List]):

        def get_text_type_equivalence(
            text_type_minim:str):

            return {
                "ANY": "typing.Any",
                "BOOL": "bool",
                "INTEGER": "int",
                "DECIMAL": "float",
                "TEXT": "str",
                "LIST": "typing.List"} \
                [text_type_minim]

        if isinstance(item_type_minim, list):
            return get_text_type_equivalence(item_type_minim[0]) \
                + "[" \
                + ", " \
                    .join(
                        map(
                            get_text_type_equivalence,
                            item_type_minim \
                                [1:])) \
                + "]"
        else:
            return get_text_type_equivalence(item_type_minim)

    def get_text_function_call(
        text_input:str,
        dict_function:typing.Dict):

        text_arguments = ",\n" \
            .join(
                [
                    text_input] \
                + m_common_functions.get_list_map(
                    iterable_items=dict_function \
                        [m_shared.Function_reference.KEY_LIST_OBJECTS_ARGUMENTS],
                    function_map=get_text_expression))

        return TEXT_PREFIX_TO_AVOID_NAME_CLASHES \
            + dict_function \
                [m_shared.Function_reference.KEY_NAME_FUNCTION] \
            + "(\n" \
            + m_common_functions.get_text_indented_one_level(text_arguments) \
            + ")"

    def get_text_expression(
        dict_expression:typing.Dict):

        def get_text_literal():

            return dict_expression \
                [m_shared.Literal.KEY_TEXT_VALUE]

        def get_text_memory_read():

            return get_text_operations(
                    text_input=TEXT_PREFIX_TO_AVOID_NAME_CLASHES \
                        + dict_expression \
                            [m_shared.Memory_read.KEY_TEXT_KEY_MEMORY],
                    list_dicts_operations=dict_expression \
                        [m_shared.Memory_read.KEY_LIST_DICTS_FUNCTION_APPLICATIONS],
                    bool_allow_memory_write=False)

        def get_text_function_reference():

            if len(dict_expression[m_shared.Function_reference.KEY_LIST_OBJECTS_ARGUMENTS]) == 0:
                return TEXT_PREFIX_TO_AVOID_NAME_CLASHES \
                    + dict_expression \
                        [m_shared.Function_reference.KEY_NAME_FUNCTION]

            TEXT_VAR_FUNCTION_REFERENCE = "x"

            return "lambda " \
                + TEXT_VAR_FUNCTION_REFERENCE \
                + ": " \
                + get_text_function_call(
                        text_input=TEXT_VAR_FUNCTION_REFERENCE,
                        dict_function=dict_expression)

        return {
            m_shared.KEY_CATEGORY_LITERAL: get_text_literal,
            m_shared.KEY_CATEGORY_MEMORY_READ: get_text_memory_read,
            m_shared.KEY_CATEGORY_FUNCTION: get_text_function_reference} \
            [dict_expression \
                [m_shared.Object_variable.KEY_TEXT_CATEGORY]] \
            ()

    def get_text_operations(
        text_input:str,
        list_dicts_operations:typing.List,
        bool_allow_memory_write:bool):

        text_python_current_expression = text_input

        text_python_finished_expressions = ""

        # TODO refactor
        for dict_operation in list_dicts_operations:

            if dict_operation[m_shared.Object_variable.KEY_TEXT_CATEGORY] == m_shared.KEY_CATEGORY_MEMORY_WRITE:
                if not bool_allow_memory_write:
                    raise Exception("memory write")

                text_key_memory = TEXT_PREFIX_TO_AVOID_NAME_CLASHES \
                    + dict_operation \
                        [m_shared.Memory_write.KEY_TEXT_KEY_MEMORY]

                text_python_finished_expressions = text_python_finished_expressions \
                    + text_key_memory \
                    + " = " \
                    + text_python_current_expression \
                    + "\n\n"

                text_python_current_expression = text_key_memory

            else:
                text_python_current_expression = get_text_function_call(
                        text_input=text_python_current_expression,
                        dict_function=dict_operation)

        # TODO refactor: return
        if bool_allow_memory_write:
            return text_python_finished_expressions \
                + "return " \
                + text_python_current_expression
        else:
            return text_python_current_expression

    def get_list_text_variable_definitions_parsed(
        list_dicts_arguments:typing.List[typing.List]):

        def get_text_variable_definitions(
            dict_argument:typing.Dict):

            return TEXT_PREFIX_TO_AVOID_NAME_CLASHES \
                + dict_argument \
                    [m_shared.Argument.KEY_TEXT_NAME] \
                + ":" \
                + get_text_type_python(dict_argument \
                    [m_shared.Argument.KEY_TEXT_TYPE])

        return m_common_functions.get_list_map(
                iterable_items=list_dicts_arguments,
                function_map=get_text_variable_definitions)

    def get_text_python_import():

        text_name_module = dict_definition \
            [m_shared.Import.KEY_NAME_MODULE]

        return "from " \
            + text_name_module \
            + " import *"

    def get_text_python_definition_class():

        text_name_class = dict_definition \
            [m_shared.Definition_datastructure.KEY_TEXT_NAME_DATASTRUCTURE]

        list_dicts_members = dict_definition \
            [m_shared.Definition_datastructure.KEY_LIST_DICTS_MEMBERS]

        def get_text_argument_constructor(
            dict_member:typing.Dict):

            return TEXT_FUNCTION \
                + dict_member \
                    [m_shared.Argument.KEY_TEXT_NAME] \
                + ":typing.Callable[[typing.Any], " \
                + get_text_type_python(
                    dict_member \
                        [m_shared.Argument.KEY_TEXT_TYPE]) \
                + "]"

        def get_text_function_call_constructor(
            dict_member:typing.Dict):

            return TEXT_FUNCTION \
                + dict_member \
                    [m_shared.Argument.KEY_TEXT_NAME] \
                + "(" \
                + TEXT_INPUT \
                + ")"

        def get_text_function_member_access(
            dict_member:typing.Dict):

            text_name_member = dict_member \
                [m_shared.Argument.KEY_TEXT_NAME]

            return "def " \
                + TEXT_PREFIX_TO_AVOID_NAME_CLASHES \
                + text_name_member[0].upper() \
                + text_name_member[1:] \
                + "(\n" \
                + m_common_functions.get_text_indented_one_level("datastructure:" \
                    + TEXT_PREFIX_TO_AVOID_NAME_CLASHES \
                    + text_name_class \
                    + "):\n\nreturn datastructure." \
                    + TEXT_PREFIX_TO_AVOID_NAME_CLASHES \
                    + text_name_member)

        text_members = "\n" \
            .join(
                get_list_text_variable_definitions_parsed(list_dicts_members))

        text_constructor = ",\n" \
            .join(
                [
                    TEXT_INPUT \
                        + ":typing.Any"] \
                + m_common_functions.get_list_map(
                    iterable_items=list_dicts_members,
                    function_map=get_text_argument_constructor)) \
            + "):\n\n" \
            + "return " \
            + TEXT_PREFIX_TO_AVOID_NAME_CLASHES \
            + text_name_class \
            + "(\n" \
            + m_common_functions.get_text_indented_one_level(
                ",\n" \
                    .join(
                        map(
                        get_text_function_call_constructor,
                        list_dicts_members)) \
                + ")")

        return "@dataclasses.dataclass()\nclass " \
            + TEXT_PREFIX_TO_AVOID_NAME_CLASHES \
            + text_name_class \
            + ":\n" \
            + m_common_functions.get_text_indented_one_level(text_members) \
            + "\n\ndef " \
            + TEXT_PREFIX_TO_AVOID_NAME_CLASHES \
            + text_name_class \
                .title() \
            + "(\n" \
            + m_common_functions.get_text_indented_one_level(text_constructor) \
            + "\n\n" \
            + "\n\n" \
                .join(
                    map(
                        get_text_function_member_access,
                        list_dicts_members))

    def get_text_python_definition_function():

        text_body = ",\n" \
            .join(
                [
                    TEXT_INPUT
                        + ":"
                        + get_text_type_python(
                            dict_definition
                                [m_shared.Definition_function.KEY_TEXT_TYPE_FUNCTION])] \
                    + get_list_text_variable_definitions_parsed(
                        dict_definition \
                            [m_shared.Definition_function.KEY_LIST_DICTS_ARGUMENTS])) \
            + "):\n\n" \
            + get_text_python_section(
                dict_definition \
                    [m_shared.Definition_function.KEY_LIST_DICTS_INNER_DEFINITIONS]) \
            + get_text_operations(
                text_input=TEXT_INPUT,
                list_dicts_operations=dict_definition \
                    [m_shared.Definition_function.KEY_LIST_DICTS_OPERATIONS],
                bool_allow_memory_write=True)

        return "def " \
            + TEXT_PREFIX_TO_AVOID_NAME_CLASHES \
            + dict_definition \
                [m_shared.Definition_function.KEY_TEXT_NAME_FUNCTION] \
            + "(\n" \
            + m_common_functions.get_text_indented_one_level(text_body)

    return {
        m_shared.KEY_CATEGORY_IMPORT: get_text_python_import,
        m_shared.KEY_CATEGORY_DEFINITION_DATASTRUCTURE: get_text_python_definition_class,
        m_shared.KEY_CATEGORY_DEFINITION_FUNCTION: get_text_python_definition_function} \
        [dict_definition
            [m_shared.Object_variable.KEY_TEXT_CATEGORY]] \
        () \
        + "\n\n"


def get_text_python_section(
    list_dicts_definitions:typing.List[typing.Dict]):

    return "" \
        .join(
            map(
                get_text_python_definition,
                list_dicts_definitions))


def get_text_python_file(
    list_dicts_definitions:typing.List[typing.Dict]):

    return "\n\n\n\nimport dataclasses\nimport typing\n\nfrom built_in_functions.built_in_functions import *\n\n\n\n\n" \
        + get_text_python_section(list_dicts_definitions)

