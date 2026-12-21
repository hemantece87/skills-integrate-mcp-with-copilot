# do search of text in a file and return the line number and the line itself
def search_text_in_file(file_path, search_text):
    with open(file_path, 'r') as file:
        for line_number, line in enumerate(file, start=1):
            if search_text in line:
                return line_number, line.strip()
    return None, None

