def split_into_chunks(text, max_chunk_size):

    if len(text) <= max_chunk_size:
        return [text]
    chunks = []
    current_chunk = ""
    paragraphs = text.split("\n\n")
    for paragraph in paragraphs:
        if len(current_chunk) + len(paragraph) <= max_chunk_size:
            current_chunk += paragraph + "\n"
        else:
            chunks.append(current_chunk)
            current_chunk = paragraph + "\n"
    if current_chunk:
        chunks.append(current_chunk)
    return chunks
