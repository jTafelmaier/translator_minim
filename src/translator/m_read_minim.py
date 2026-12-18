



import typing

from src.auxiliary import m_common_functions
from src.auxiliary import m_shared




def get_list_data_parsed_ll(
    list_file:typing.List):

    KEYWORD_IMPORT = "IMPORT"
    KEYWORD_DEFINITION_FUNCTION = "WHERE"
    KEYWORD_DEFINITION_DATASTRUCTURE = "DATA"
    KEYWORD_FUNCTION_CALL = "|"
    KEYWORD_MEMORY_WRITE = "+"

    def get_dict_parsed_definition(
        item_definition:typing.Union[typing.Dict, typing.List]):

        def get_dict_parsed_import():

            text_name_module = item_definition \
                [m_common_functions.KEY_LIST_TOKENS] \
                [1]

            return {
                m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_IMPORT,
                m_shared.Import.KEY_NAME_MODULE: text_name_module}

        def get_dict_parsed_function(
            token:typing.Union[str, typing.List]):

            if isinstance(token, list):
                list_tokens = token
            else:
                list_tokens = [token]

            text_name = list_tokens \
                [0]

            list_dicts_arguments = list(
                    map(
                        get_dict_parsed_expression,
                        list_tokens[1:]))

            return {
                m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_FUNCTION,
                m_shared.Function_reference.KEY_NAME_FUNCTION: text_name,
                m_shared.Function_reference.KEY_ARRAY_OBJECTS_ARGUMENTS: list_dicts_arguments}

        def get_dict_parsed_expression(
            token:typing.Union[str, typing.List]):

            if isinstance(token, list):
                text_token_first = token \
                    [0]
            else:
                text_token_first = token

            if text_token_first[0].isupper():
                return get_dict_parsed_function(token)
            elif text_token_first[0].islower():
                # TODO refactor?
                list_operations = list(
                        map(
                            get_dict_parsed_function,
                            list(
                                m_common_functions.get_iterator_lists_split(
                                    list_input=token[1:],
                                    function_start_new_list=lambda x: x == KEYWORD_FUNCTION_CALL,
                                    bool_include_split_item=False)) \
                                [1:]))

                return {
                    m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_MEMORY_READ,
                    m_shared.Memory_read.KEY_TEXT_KEY_MEMORY: text_token_first,
                    m_shared.Memory_read.KEY_OPERATIONS: list_operations}
            else:
                return {
                    m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_LITERAL,
                    m_shared.Literal.KEY_TEXT_VALUE: text_token_first}

        def get_dict_parsed_memory_write(
            list_tokens:typing.List[str]):

            text_key_memory = list_tokens \
                [0]

            return {
                m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_MEMORY_WRITE,
                m_shared.Memory_write.KEY_TEXT_KEY_MEMORY: text_key_memory}

        if isinstance(item_definition, dict):

            list_tokens = item_definition \
                [m_common_functions.KEY_LIST_TOKENS]

            if len(list_tokens) == 0:
                return None
            elif list_tokens[0] == KEYWORD_IMPORT:
                return get_dict_parsed_import()
            else:
                raise m_shared.LanguageViolation(
                        index_line=item_definition[m_common_functions.KEY_INDEX_LINE],
                        text="One-line definition that is not an import")

        list_definition = item_definition

        # TODO refactor: as function
        list_tokens_first = list_definition \
            [0] \
            [m_common_functions.KEY_LIST_TOKENS]

        def get_dict_definition_datastructure():

            def get_list_tokens_member(
                dict_member:typing.Dict):

                return dict_member \
                    [m_common_functions.KEY_LIST_TOKENS] \
                    [1:]

            text_name_datastructure = list_tokens_first \
                [1]

            list_lists_tokens_members = list(
                    map(
                        get_list_tokens_member,
                        list_definition \
                            [1:]))

            return {
                m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_DEFINITION_DATASTRUCTURE,
                m_shared.Definition_datastructure.KEY_TEXT_NAME_DATASTRUCTURE: text_name_datastructure,
                m_shared.Definition_datastructure.KEY_ARRAY_ARRAYS_TOKENS_MEMBERS: list_lists_tokens_members}

        def get_dict_definition_function():

            def is_operation(
                item_block:typing.Union[typing.Dict, typing.List]):

                if isinstance(item_block, list):
                    return False

                return item_block \
                    [m_common_functions.KEY_LIST_TOKENS] \
                    [0] \
                    == KEYWORD_FUNCTION_CALL

            def is_not_operation(
                item_block:typing.Union[typing.Dict, typing.List]):

                return not is_operation(item_block)

            def get_list_tokens_argument(
                item:typing.Dict):

                # TODO extend
                return item \
                    [m_common_functions.KEY_LIST_TOKENS] \
                    [1:]

            def get_dict_parsed_operation(
                item:typing.Dict):

                list_tokens = item \
                    [m_common_functions.KEY_LIST_TOKENS]

                return {
                    KEYWORD_FUNCTION_CALL: get_dict_parsed_function,
                    KEYWORD_MEMORY_WRITE: get_dict_parsed_memory_write} \
                    [list_tokens[0]] \
                    (list_tokens[1:])

            text_type_function = list_tokens_first \
                [1]

            text_name_function = list_tokens_first \
                [2]

            list_items_arguments, \
            list_items_remaining = m_common_functions.get_pair_lists_partition(
                    list_items=list_definition \
                        [1:],
                    function_begin_second=is_operation)

            list_items_operations, \
            list_items_inner_definitions = m_common_functions.get_pair_lists_partition(
                    list_items=list_items_remaining,
                    function_begin_second=is_not_operation)

            list_lists_tokens_arguments = list(
                    map(
                        get_list_tokens_argument,
                        list_items_arguments))

            list_dicts_parsed_operations = list(
                    map(
                        get_dict_parsed_operation,
                        list_items_operations))

            list_dicts_parsed_inner_definitions = list(
                    map(
                        get_dict_parsed_definition,
                        list_items_inner_definitions))

            return {
                m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_DEFINITION_FUNCTION,
                m_shared.Definition_function.KEY_TEXT_TYPE_FUNCTION: text_type_function,
                m_shared.Definition_function.KEY_TEXT_NAME_FUNCTION: text_name_function,
                m_shared.Definition_function.KEY_ARRAY_ARRAYS_TOKENS_ARGUMENTS: list_lists_tokens_arguments,
                m_shared.Definition_function.KEY_ARRAY_DICTS_OPERATIONS: list_dicts_parsed_operations,
                m_shared.Definition_function.KEY_ARRAY_DICTS_INNER_DEFINITIONS: list_dicts_parsed_inner_definitions}

        return {
            KEYWORD_DEFINITION_DATASTRUCTURE: get_dict_definition_datastructure,
            KEYWORD_DEFINITION_FUNCTION: get_dict_definition_function} \
            [list_tokens_first[0]] \
            ()

    return list(
            filter(
                lambda x: x is not None,
                map(
                    get_dict_parsed_definition,
                    list_file)))

