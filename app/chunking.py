# def chunk_text(text: str, size: int = 800, overlap: int = 100) -> list[str]:
#     if size <= 0 or overlap < 0 or overlap >= size:
#         raise ValueError

#     if len(text) == 0 or text.strip() == "":
#         return []
    
#     first_pointer = 0
#     second_pointer = size
#     list = []
#     while first_pointer < len(text) :
#         list.append(text[first_pointer:second_pointer])
#         if(second_pointer >= len(text)):
#             return list
#         first_pointer = first_pointer + size - overlap
#         second_pointer = second_pointer + size - overlap

#     return list

# Cleaner For loop Version
def chunk_text(text: str, size: int = 800, overlap: int = 100) -> list[str]:
    if size <= 0 or overlap < 0 or overlap >= size:
        raise ValueError("invalid size or overlap")

    if not text.strip():
        return []

    chunks = []
    for start in range(0, len(text), size - overlap):
        chunks.append(text[start:start + size])
        if start + size >= len(text):
            break
    return chunks