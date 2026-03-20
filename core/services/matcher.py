def calculate_score(keyword, content):
    keyword = keyword.lower()

    if keyword in content.title.lower():
        if keyword == content.title.lower():
            return 100
        return 70

    if keyword in content.body.lower():
        return 40

    return 0