def categorize(track):
    if track["energy"] is None:
        return "Unsorted"

    if track["energy"] < 0.4 and track["valence"] < 0.5:
        return "Late Night"

    if track["energy"] > 0.7:
        return "High Energy"

    if track["danceability"] > 0.7:
        return "Groovy"

    return "Chill"