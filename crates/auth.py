import os
from spotipy import Spotify
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv

load_dotenv()

def get_spotify():
    auth_manager = SpotifyOAuth(
        scope="user-library-read playlist-modify-public playlist-modify-private user-follow-read",
        cache_path=".cache",   # 👈 explicitly define cache
        open_browser=True
    )

    return Spotify(auth_manager=auth_manager)