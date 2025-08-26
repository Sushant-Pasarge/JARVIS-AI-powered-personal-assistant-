# features/music_control.py

import pafy
import vlc
import time
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from comtypes import CLSCTX_ALL
import ctypes

# Global YouTube player instance
class YouTubePlayer:
    def __init__(self, playlist):
        self.playlist = playlist
        self.index = 0
        self.player = None

    def play_current(self):
        try:
            url = self.playlist[self.index]
            video = pafy.new(url)
            best = video.getbestaudio()
            playurl = best.url
            self.player = vlc.MediaPlayer(playurl)
            self.player.play()
            time.sleep(1.5)  # wait for buffering
        except Exception as e:
            print("Error playing song:", e)

    def pause(self):
        if self.player:
            self.player.pause()

    def resume(self):
        if self.player:
            self.player.play()

    def stop(self):
        if self.player:
            self.player.stop()

    def next_song(self):
        if self.player:
            self.player.stop()
        self.index = (self.index + 1) % len(self.playlist)
        self.play_current()


# System Volume Control
def change_volume(direction='up'):
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = ctypes.cast(interface, ctypes.POINTER(IAudioEndpointVolume))
    
    current = volume.GetMasterVolumeLevelScalar()
    if direction == 'up':
        volume.SetMasterVolumeLevelScalar(min(current + 0.1, 1.0), None)
    elif direction == 'down':
        volume.SetMasterVolumeLevelScalar(max(current - 0.1, 0.0), None)

