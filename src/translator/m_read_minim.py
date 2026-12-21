



import typing

from src.auxiliary import m_common_functions
from src.auxiliary import m_shared




def get_list_data_parsed_minim(
    list_file:typing.List):

    KEYWORD_IMPORT = "IMPORT"
    KEYWORD_FUNCTION_CHAIN = "|"
    KEYWORD_MEMORY_WRITE = "+"
    KEYWORD_MEMORY_LOCATION = "#"

    def is_not_import(
        item_file:typing.Union[typing.Dict, typing.List]):

        return isinstance(
                item_file,
                list)

    def get_dict_parsed_import(
        item:typing.Dict):

        text_token_first, \
        text_name_module = item \
            [m_common_functions.KEY_LIST_TOKENS]

        if text_token_first != KEYWORD_IMPORT:
            raise m_shared.LanguageViolation(
                    index_line=item[m_common_functions.KEY_INDEX_LINE],
                    text="One-line definition that is not an import")

        return {
            m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_IMPORT,
            m_shared.Import.KEY_NAME_MODULE: text_name_module}

    def get_dict_parsed_definition(
        list_definition:typing.List):

        def get_dict_parsed_argument(
            item:typing.Dict):

            _, \
            text_type, \
            text_name = item \
                [m_common_functions.KEY_LIST_TOKENS]

            return {
                m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_ARGUMENT,
                m_shared.Argument.KEY_TEXT_NAME: text_name[1:],
                m_shared.Argument.KEY_TEXT_TYPE: text_type}

        def get_dict_parsed_function_reference(
            list_tokens:typing.List):

            text_name = list_tokens \
                [0]

            list_dicts_arguments = m_common_functions.get_list_map(
                    iterable_items=list_tokens \
                        [1:],
                    function_map=get_dict_parsed_expression)

            return {
                m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_FUNCTION_REFERENCE,
                m_shared.Function_reference.KEY_NAME_FUNCTION: text_name,
                m_shared.Function_reference.KEY_LIST_OBJECTS_ARGUMENTS: list_dicts_arguments}

        def get_dict_parsed_function_chain(
            token:typing.Union[str, typing.List]):

            if isinstance(token, list):
                list_tokens = token
            else:
                list_tokens = [token]

            list_dicts_function_references = m_common_functions.get_list_map(
                    iterable_items=m_common_functions.get_iterator_lists_split(
                        list_input=list_tokens,
                        function_start_new_list=lambda token: token == KEYWORD_FUNCTION_CHAIN,
                        bool_include_split_item=False),
                    function_map=get_dict_parsed_function_reference)

            return {
                m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_FUNCTION_CHAIN,
                m_shared.Function_chain.KEY_LIST_DICTS_FUNCTION_REFERENCES: list_dicts_function_references}

        def get_dict_parsed_expression(
            token:typing.Union[str, typing.List]):

            if isinstance(token, list):
                text_token_first = token \
                    [0]
            else:
                text_token_first = token

            # TODO refactor?
            if text_token_first[0].isupper():
                return get_dict_parsed_function_chain(token)
            elif text_token_first == KEYWORD_FUNCTION_CHAIN:
                return get_dict_parsed_function_chain(token[1:])
            elif text_token_first[0] == KEYWORD_MEMORY_LOCATION:

                # TODO refactor
                list_dicts_function_references = m_common_functions.get_list_map(
                        iterable_items=list(
                                m_common_functions.get_iterator_lists_split(
                                    list_input=token[1:],
                                    function_start_new_list=lambda token: token == KEYWORD_FUNCTION_CHAIN,
                                    bool_include_split_item=False)) \
                            [1:],
                        function_map=get_dict_parsed_function_reference)

                return {
                    m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_MEMORY_READ,
                    m_shared.Memory_read.KEY_TEXT_KEY_MEMORY: text_token_first[1:],
                    m_shared.Memory_read.KEY_LIST_DICTS_FUNCTION_APPLICATIONS: list_dicts_function_references}
            else:
                return {
                    m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_LITERAL,
                    m_shared.Literal.KEY_TEXT_VALUE: text_token_first}

        def get_dict_parsed_memory_write(
            list_tokens:typing.List[str]):

            text_key_memory = list_tokens \
                [0] \
                [1:]

            return {
                m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_MEMORY_WRITE,
                m_shared.Memory_write.KEY_TEXT_KEY_MEMORY: text_key_memory}

        def get_list_tokens_first():

            return list_definition \
                [0] \
                [m_common_functions.KEY_LIST_TOKENS]

        def get_dict_definition_datastructure():

            text_name_datastructure = get_list_tokens_first() \
                [1]

            list_dicts_members = m_common_functions.get_list_map(
                    iterable_items=list_definition \
                        [1:],
                    function_map=get_dict_parsed_argument)

            return {
                m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_DEFINITION_DATASTRUCTURE,
                m_shared.Definition_datastructure.KEY_TEXT_NAME_DATASTRUCTURE: text_name_datastructure,
                m_shared.Definition_datastructure.KEY_LIST_DICTS_MEMBERS: list_dicts_members}

        def get_dict_definition_function():

            def is_operation(
                item_block:typing.Union[typing.Dict, typing.List]):

                if isinstance(item_block, list):
                    return False

                return item_block \
                    [m_common_functions.KEY_LIST_TOKENS] \
                    [0] \
                    in {
                        KEYWORD_FUNCTION_CHAIN,
                        KEYWORD_MEMORY_WRITE}

            def is_not_operation(
                item_block:typing.Union[typing.Dict, typing.List]):

                return not is_operation(item_block)

            def get_dict_parsed_operation(
                item:typing.Dict):

                list_tokens = item \
                    [m_common_functions.KEY_LIST_TOKENS]

                return {
                    KEYWORD_FUNCTION_CHAIN: get_dict_parsed_function_reference,
                    KEYWORD_MEMORY_WRITE: get_dict_parsed_memory_write} \
                    [list_tokens[0]] \
                    (list_tokens[1:])

            _, \
            text_name_function = get_list_tokens_first()

            list_items_arguments, \
            list_items_remaining = m_common_functions.get_pair_lists_partition(
                    list_items=list_definition \
                        [1:],
                    function_begin_second=is_operation)

            list_items_operations, \
            list_items_inner_definitions = m_common_functions.get_pair_lists_partition(
                    list_items=list_items_remaining,
                    function_begin_second=is_not_operation)

            list_dicts_arguments = m_common_functions.get_list_map(
                    iterable_items=list_items_arguments,
                    function_map=get_dict_parsed_argument)

            list_dicts_parsed_operations = m_common_functions.get_list_map(
                    iterable_items=list_items_operations,
                    function_map=get_dict_parsed_operation)

            list_dicts_parsed_inner_definitions = m_common_functions.get_list_map(
                    iterable_items=list_items_inner_definitions,
                    function_map=get_dict_parsed_definition)

            return {
                m_shared.Object_variable.KEY_TEXT_CATEGORY: m_shared.KEY_CATEGORY_DEFINITION_FUNCTION,
                m_shared.Definition_function.KEY_TEXT_NAME_FUNCTION: text_name_function,
                m_shared.Definition_function.KEY_LIST_DICTS_ARGUMENTS: list_dicts_arguments,
                m_shared.Definition_function.KEY_LIST_DICTS_OPERATIONS: list_dicts_parsed_operations,
                m_shared.Definition_function.KEY_LIST_DICTS_INNER_DEFINITIONS: list_dicts_parsed_inner_definitions}

        if get_list_tokens_first()[1].isupper():
            return get_dict_definition_datastructure()
        else:
            return get_dict_definition_function()

    list_items_imports, \
    list_items_definitions = m_common_functions.get_pair_lists_partition(
            list_items=list_file,
            function_begin_second=is_not_import)

    return m_common_functions.get_list_map(
            iterable_items=list_items_imports,
            function_map=get_dict_parsed_import) \
        + m_common_functions.get_list_map(
                iterable_items=list_items_definitions,
                function_map=get_dict_parsed_definition)

