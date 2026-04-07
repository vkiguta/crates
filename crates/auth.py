import os
from spotipy import Spotify
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv

load_dotenv()

def get_spotify():
    return Spotify(
        auth_manager=SpotifyOAuth(
            scope="user-library-read playlist-modify-public playlist-modify-private user-follow-read"
        )
    )