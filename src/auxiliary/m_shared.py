



KEY_CATEGORY_IMPORT = "import"
KEY_CATEGORY_DEFINITION_DATASTRUCTURE = "definition_datastructure"
KEY_CATEGORY_DEFINITION_FUNCTION = "definition_function"
KEY_CATEGORY_ARGUMENT = "argument"
KEY_CATEGORY_LITERAL = "literal"
KEY_CATEGORY_FUNCTION_CHAIN = "function_chain"
KEY_CATEGORY_FUNCTION_REFERENCE = "function_reference"
KEY_CATEGORY_MEMORY_READ = "memory_read"
KEY_CATEGORY_MEMORY_WRITE = "memory_write"


class Object_variable:

    KEY_TEXT_CATEGORY = "category"


class Import:

    KEY_NAME_MODULE = "name_module"


class Definition_datastructure:

    KEY_TEXT_NAME_DATASTRUCTURE = "name_datastructure"
    KEY_LIST_DICTS_MEMBERS = "members"


class Definition_function:

    KEY_TEXT_NAME_FUNCTION = "name_function"
    KEY_LIST_DICTS_ARGUMENTS = "arguments"
    KEY_LIST_DICTS_OPERATIONS = "operations"
    KEY_LIST_DICTS_INNER_DEFINITIONS = "inner_definitions"


class Argument:

    KEY_TEXT_NAME = "name"
    KEY_TEXT_TYPE = "type"


class Function_chain:

    KEY_LIST_DICTS_FUNCTION_REFERENCES = "function_references"


class Function_reference:

    KEY_NAME_FUNCTION = "name_function"
    KEY_LIST_OBJECTS_ARGUMENTS = "arguments"


class Memory_write:

    KEY_TEXT_KEY_MEMORY = "key_memory_write"


class Memory_read:

    KEY_TEXT_KEY_MEMORY = "key_memory_read"
    KEY_LIST_DICTS_FUNCTION_APPLICATIONS = "function_applications"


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

