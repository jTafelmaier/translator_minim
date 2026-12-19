

import json
import typing

from src.auxiliary import m_common_functions
from src.translator import m_read_minim
from src.translator import m_write_python




def get_text_python(
    text_minim:str):

    def save_json(
        name_file:str,
        item_json:typing.Union[typing.Dict, typing.List]):

        with open(name_file, "w", encoding="utf-8") as file_json:
            file_json \
                .write(json.dumps(
                    obj=item_json,
                    indent=4,
                    ensure_ascii=False))

    item_blocks = m_common_functions.get_item_tokens(text_minim)

    # save_json(
    #         name_file="tokens_minim.json",
    #         item_json=item_blocks)

    list_data = m_read_minim.get_list_data_parsed_minim(item_blocks)

    # save_json(
    #         name_file="data_minim.json",
    #         item_json=list_data)

    return m_write_python.get_text_python_file(list_data)

