from flask import make_response
from xml.etree.ElementTree import Element, tostring
import xml.dom.minidom
import dicttoxml


# -----------------------------
# 1. VALIDATION LOGIC
# -----------------------------
def validate_book_data(data, required=False):
    errors = {}

    if required:
        for field in ['title', 'author']:
            if not data.get(field):
                errors[field] = f"{field} is required"

    if 'title' in data and data.get('title') is not None and not isinstance(data['title'], str):
        errors['title'] = "title must be a string"

    if 'author' in data and data.get('author') is not None and not isinstance(data['author'], str):
        errors['author'] = "author must be a string"

    if 'year_published' in data and data.get('year_published') is not None:
        try:
            y = int(data['year_published'])
            if y < 0 or y > 2100:
                errors['year_published'] = "year_published out of range"
        except Exception:
            errors['year_published'] = "year_published must be an integer"

    if 'isbn' in data and data.get('isbn') is not None and not isinstance(data['isbn'], str):
        errors['isbn'] = "isbn must be a string"

    return (len(errors) == 0), errors


# -----------------------------
# 2. YOUR ORIGINAL CUSTOM XML PARSER
# -----------------------------
def dict_to_xml(data_dict):
    root_name = list(data_dict.keys())[0]
    root = Element(root_name)

    def build(elem, value):
        if isinstance(value, dict):
            for k, v in value.items():
                child = Element(str(k))
                elem.append(child)
                build(child, v)
        elif isinstance(value, list):
            for item in value:
                item_elem = Element('item')
                elem.append(item_elem)
                build(item_elem, item)
        else:
            elem.text = str(value) if value is not None else ''

    build(root, data_dict[root_name])

    rough = tostring(root, 'utf-8')
    reparsed = xml.dom.minidom.parseString(rough)
    return reparsed.toprettyxml(indent="  ")


# -----------------------------
# 3. NEW: XML OUTPUT FOR API RESPONSES
# -----------------------------
def to_xml(data):
    """
    Wrapper to convert Python dict into XML HTTP response.
    Uses dicttoxml for clean conversion.
    """
    xml_data = dicttoxml.dicttoxml(data, custom_root='response', attr_type=False)
    response = make_response(xml_data)
    response.headers['Content-Type'] = 'application/xml'
    return response
