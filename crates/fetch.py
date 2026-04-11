from crates.auth import get_spotify


def get_liked_tracks(limit=None):
    sp = get_spotify()

    tracks = []
    results = sp.current_user_saved_tracks(limit=50)

    while results:
        for item in results["items"]:
            track = item["track"]

            tracks.append({
                "id": track["id"],
                "name": track["name"],
                "artist": track["artists"][0]["name"],
                "artist_id": track["artists"][0]["id"],
            })

            if limit and len(tracks) >= limit:
                return tracks

        if results["next"]:
            results = sp.next(results)
        else:
            break

    return tracks