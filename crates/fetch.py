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

def enrich_with_audio_features(tracks):
    sp = get_spotify()

    ids = [t["id"] for t in tracks if t["id"]]
    features = sp.audio_features(ids)

    for track, feature in zip(tracks, features):
        if feature:
            track["energy"] = feature["energy"]
            track["valence"] = feature["valence"]
            track["danceability"] = feature["danceability"]
        else:
            track["energy"] = None
            track["valence"] = None
            track["danceability"] = None

    return tracks