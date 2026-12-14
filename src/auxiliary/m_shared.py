



KEY_CATEGORY_IMPORT = "import"
KEY_CATEGORY_DEFINITION_DATASTRUCTURE = "definition_datastructure"
KEY_CATEGORY_DEFINITION_FUNCTION = "definition_function"
KEY_CATEGORY_LITERAL = "literal"
KEY_CATEGORY_FUNCTION = "function"
KEY_CATEGORY_DATASTRUCTURE_CONSTRUCTOR = "datastructure_constructor"
KEY_CATEGORY_DATASTRUCTURE_ACCESS = "datastructure_access"
KEY_CATEGORY_MEMORY_READ = "memory_read"
KEY_CATEGORY_MEMORY_WRITE = "memory_write"


class Object_variable:

    KEY_TEXT_CATEGORY = "category"


class Import:

    KEY_NAME_MODULE = "name_module"


class Definition_datastructure:

    KEY_TEXT_NAME_DATASTRUCTURE = "name_datastructure"
    KEY_ARRAY_ARRAYS_TOKENS_MEMBERS = "members"


class Definition_function:

    KEY_TEXT_TYPE_FUNCTION = "type_function"
    KEY_TEXT_NAME_FUNCTION = "name_function"
    KEY_ARRAY_ARRAYS_TOKENS_ARGUMENTS = "arguments"
    KEY_ARRAY_DICTS_OPERATIONS = "operations"
    KEY_ARRAY_DICTS_INNER_DEFINITIONS = "inner_definitions"


class Function_reference:

    KEY_NAME_FUNCTION = "name_function"
    KEY_ARRAY_OBJECTS_ARGUMENTS = "arguments"


class Memory_write:

    KEY_TEXT_KEY_MEMORY = "key_memory_write"


class Memory_read:

    KEY_TEXT_KEY_MEMORY = "key_memory_read"


class Literal:

    KEY_TEXT_VALUE = "value"


class LanguageViolation(Exception):

    def __init__(
        self,
        index_line:int,
        text:str):

        self.index_line = index_line
        self.text = text

        super().__init__()

    def __str__(self):

        return "line " \
            + str(
                self.index_line
                    + 1) \
            + ": " \
            + self.text

