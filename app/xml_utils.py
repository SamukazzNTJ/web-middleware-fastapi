import xmltodict
from typing import Dict

def dict_to_xml(d: Dict, root_name: str = "root") -> str:
    return xmltodict.unparse({root_name: d}, pretty=True)

def xml_to_dict(xml_str: str) -> Dict:
    return xmltodict.parse(xml_str)
